/* Minimal, independent, auditable C99 forward RUP proof checker (2-watched literals).
 * Usage: rup_check_fast <cnf_file> <drup_file>
 *   cnf_file : DIMACS-like clauses, one clause per line ending with 0 (comments 'c'/'p' ignored).
 *   drup_file: DRUP lines 'l1 l2 ... 0' or 'd l1 l2 ... 0'.
 * Exit code: 0 iff every added lemma is RUP w.r.t. current active clauses and [] is derived;
 *            1 otherwise (including any non-RUP/RAT-only lemma or missing empty clause).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct {
    int *lits;
    int len;
    int alive;
    uint64_t hash;
    int next_hash;
} Clause;

typedef struct {
    int *data;
    int len;
    int cap;
} IntVec;

static void iv_push(IntVec *v, int x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 8;
        v->data = (int *)realloc(v->data, (size_t)v->cap * sizeof(int));
    }
    v->data[v->len++] = x;
}

static int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

static uint64_t hash_clause(const int *lits, int len) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < len; i++) {
        h ^= (uint64_t)(uint32_t)lits[i];
        h *= 1099511628211ULL;
    }
    return h;
}

#define HT_BITS 20
#define HT_SIZE (1 << HT_BITS)
#define HT_MASK (HT_SIZE - 1)

static Clause *clauses = NULL;
static int n_clauses = 0, cap_clauses = 0;
static int ht_head[HT_SIZE];

static IntVec *watches = NULL;
static int max_var = 0;
static IntVec units = {NULL, 0, 0};

static int8_t *val = NULL;
static int *trail = NULL;
static int cap_trail = 0;

static inline int lit_idx(int l) { return l > 0 ? (2 * l) : (2 * (-l) + 1); }

static void ensure_var(int v) {
    if (v <= max_var) return;
    int new_max = max_var ? max_var : 1024;
    while (new_max < v) new_max *= 2;
    int old_n = 2 * (max_var + 1);
    int new_n = 2 * (new_max + 1);
    watches = (IntVec *)realloc(watches, (size_t)new_n * sizeof(IntVec));
    memset(watches + old_n, 0, (size_t)(new_n - old_n) * sizeof(IntVec));
    val = (int8_t *)realloc(val, (size_t)(new_max + 1) * sizeof(int8_t));
    memset(val + max_var + 1, 0, (size_t)(new_max - max_var) * sizeof(int8_t));
    if (cap_trail < new_max + 4) {
        cap_trail = new_max + 4;
        trail = (int *)realloc(trail, (size_t)cap_trail * sizeof(int));
    }
    max_var = new_max;
}

static int add_clause(int *buf, int len) {
    /* Deduplicate preserving exact set of literals */
    if (len > 1) {
        qsort(buf, (size_t)len, sizeof(int), cmp_int);
        int w = 0;
        for (int i = 0; i < len; i++) {
            if (i == 0 || buf[i] != buf[i - 1]) buf[w++] = buf[i];
        }
        len = w;
    }
    for (int i = 0; i < len; i++) {
        int v = buf[i] > 0 ? buf[i] : -buf[i];
        if (v > max_var) ensure_var(v);
    }
    if (n_clauses == cap_clauses) {
        cap_clauses = cap_clauses ? cap_clauses * 2 : 16384;
        clauses = (Clause *)realloc(clauses, (size_t)cap_clauses * sizeof(Clause));
    }
    int cid = n_clauses++;
    Clause *c = &clauses[cid];
    c->lits = (int *)malloc((size_t)(len > 0 ? len : 1) * sizeof(int));
    if (len > 0) memcpy(c->lits, buf, (size_t)len * sizeof(int));
    c->len = len;
    c->alive = 1;
    c->hash = hash_clause(buf, len);
    int b = (int)(c->hash & HT_MASK);
    c->next_hash = ht_head[b];
    ht_head[b] = cid;

    if (len == 1) {
        iv_push(&units, cid);
    } else if (len >= 2) {
        iv_push(&watches[lit_idx(c->lits[0])], cid);
        iv_push(&watches[lit_idx(c->lits[1])], cid);
    }
    return cid;
}

static int same_multiset(const int *sorted_a, int len, const int *lits_b) {
    /* Compare clause lits_b (which may have watches swapped) against sorted_a */
    for (int i = 0; i < len; i++) {
        int target = sorted_a[i];
        int found = 0;
        for (int j = 0; j < len; j++) {
            if (lits_b[j] == target) { found = 1; break; }
        }
        if (!found) return 0;
    }
    return 1;
}

static void delete_clause(int *buf, int len) {
    if (len > 1) {
        qsort(buf, (size_t)len, sizeof(int), cmp_int);
        int w = 0;
        for (int i = 0; i < len; i++) {
            if (i == 0 || buf[i] != buf[i - 1]) buf[w++] = buf[i];
        }
        len = w;
    }
    uint64_t h = hash_clause(buf, len);
    int b = (int)(h & HT_MASK);
    for (int cid = ht_head[b]; cid != -1; cid = clauses[cid].next_hash) {
        Clause *c = &clauses[cid];
        if (c->alive && c->len == len && c->hash == h && same_multiset(buf, len, c->lits)) {
            c->alive = 0;
            return;
        }
    }
}

static inline int assign_lit(int l, int *tlen) {
    int v = l > 0 ? l : -l;
    int8_t want = l > 0 ? 1 : -1;
    if (val[v] == -want) return 0;
    if (val[v] == 0) {
        val[v] = want;
        trail[(*tlen)++] = l;
    }
    return 1;
}

static inline int is_true(int l) {
    int v = l > 0 ? l : -l;
    return val[v] == (l > 0 ? 1 : -1);
}

static inline int is_false(int l) {
    int v = l > 0 ? l : -l;
    return val[v] == (l > 0 ? -1 : 1);
}

static int propagate_rup(const int *lem, int len) {
    int tlen = 0;
    int conflict = 0;

    for (int i = 0; i < len; i++) {
        int l = -lem[i];
        int v = l > 0 ? l : -l;
        if (v > max_var) ensure_var(v);
        if (!assign_lit(l, &tlen)) { conflict = 1; break; }
    }
    if (!conflict) {
        int w = 0;
        for (int i = 0; i < units.len; i++) {
            int cid = units.data[i];
            if (!clauses[cid].alive) continue;
            units.data[w++] = cid;
            if (!assign_lit(clauses[cid].lits[0], &tlen)) {
                /* finish compacting remaining alive pointers later? no, just keep rest */
                for (int r = i + 1; r < units.len; r++) units.data[w++] = units.data[r];
                conflict = 1;
                break;
            }
        }
        units.len = w;
    }

    int ti = 0;
    while (!conflict && ti < tlen) {
        int l = trail[ti++];
        int fl = -l;
        IntVec *wl = &watches[lit_idx(fl)];
        int j = 0;
        while (j < wl->len) {
            int cid = wl->data[j];
            Clause *c = &clauses[cid];
            if (!c->alive) {
                wl->data[j] = wl->data[--wl->len];
                continue;
            }
            int *cl = c->lits;
            if (cl[0] == fl) { int tmp = cl[0]; cl[0] = cl[1]; cl[1] = tmp; }
            if (cl[1] != fl) {
                wl->data[j] = wl->data[--wl->len];
                continue;
            }
            if (is_true(cl[0])) { j++; continue; }
            int found = 0;
            for (int k = 2; k < c->len; k++) {
                if (!is_false(cl[k])) {
                    int tmp = cl[1]; cl[1] = cl[k]; cl[k] = tmp;
                    iv_push(&watches[lit_idx(cl[1])], cid);
                    wl->data[j] = wl->data[--wl->len];
                    found = 1;
                    break;
                }
            }
            if (found) continue;
            if (is_false(cl[0])) { conflict = 1; break; }
            if (!assign_lit(cl[0], &tlen)) { conflict = 1; break; }
            j++;
        }
    }

    for (int i = 0; i < tlen; i++) {
        int l = trail[i];
        val[l > 0 ? l : -l] = 0;
    }
    return conflict;
}

static int parse_line(char *line, int *is_del, int **buf, int *cap) {
    char *p = line;
    while (*p == ' ' || *p == '\t') p++;
    if (*p == '\0' || *p == '\n' || *p == '\r' || *p == 'c' || *p == 'p') return -1;
    *is_del = 0;
    if (*p == 'd' && (p[1] == ' ' || p[1] == '\t')) {
        *is_del = 1;
        p += 2;
    }
    int len = 0;
    while (*p) {
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '\0' || *p == '\n' || *p == '\r') break;
        char *end = NULL;
        long x = strtol(p, &end, 10);
        if (end == p) break;
        p = end;
        if (x == 0) break;
        if (len == *cap) {
            *cap = *cap ? (*cap * 2) : 64;
            *buf = (int *)realloc(*buf, (size_t)(*cap) * sizeof(int));
        }
        (*buf)[len++] = (int)x;
    }
    return len;
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <cnf> <drup>\n", argv[0]);
        return 2;
    }
    memset(ht_head, -1, sizeof(ht_head));
    ensure_var(1024);

    FILE *fc = fopen(argv[1], "r");
    if (!fc) { perror("open cnf"); return 2; }
    char *line = NULL;
    size_t lcap = 0;
    int *buf = NULL, bcap = 0;
    int is_del = 0;

    while (getline(&line, &lcap, fc) != -1) {
        int len = parse_line(line, &is_del, &buf, &bcap);
        if (len < 0) continue;
        if (len == 0) { fclose(fc); return 0; }
        add_clause(buf, len);
    }
    fclose(fc);

    FILE *fp = fopen(argv[2], "r");
    if (!fp) { perror("open drup"); return 2; }
    int derived_empty = 0;
    while (getline(&line, &lcap, fp) != -1) {
        int len = parse_line(line, &is_del, &buf, &bcap);
        if (len < 0) continue;
        if (is_del) {
            delete_clause(buf, len);
            continue;
        }
        if (!propagate_rup(buf, len)) {
            fclose(fp);
            return 1;
        }
        if (len == 0) {
            derived_empty = 1;
            break;
        }
        add_clause(buf, len);
    }
    fclose(fp);
    if (!derived_empty) {
        if (!propagate_rup(NULL, 0)) return 1;
    }
    return 0;
}
