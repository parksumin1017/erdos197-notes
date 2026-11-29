/* rupc: C port of rup_check.py (same algorithm, written here; no external code).
   Forward RUP checking with deletions honoured and two watched literals. For each lemma, propagation starts
   from scratch: the negated lemma, plus every unit clause, then watched-literal propagation.
   Input file: "p V" line, then CNF clauses "l1 ... 0", then a line "proof", then DRUP lines ("d ..." deletes).
   Output: "OK" if every lemma is RUP and the empty clause is derived (or the CNF contains it), else "FAIL k". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int NV;
typedef struct { int *l; int n; int alive; } Cl;
static Cl *C; static int nC, capC;
typedef struct { int *a; int n, cap; } Vec;
static Vec *W;            /* watch lists indexed by lit index */
static Vec units;         /* clause ids of unit clauses */
static signed char *val;  /* per lit index: 1 true */
static int *trail; static int ntr;
/* hash map sorted-clause -> stack of ids */
typedef struct HE { unsigned long long h; int n; int *lits; Vec ids; struct HE *next; } HE;
static HE **HT; static size_t HTS = 1u << 22;

static inline int li(int l) { return l > 0 ? 2 * l : -2 * l + 1; }
static void vpush(Vec *v, int x) { if (v->n == v->cap) { v->cap = v->cap ? 2 * v->cap : 4; v->a = realloc(v->a, sizeof(int) * v->cap); } v->a[v->n++] = x; }
static int cmpi(const void *a, const void *b) { int x = *(int *)a, y = *(int *)b; return (x > y) - (x < y); }
static unsigned long long hsh(int *s, int n) { unsigned long long h = 1469598103934665603ULL; for (int i = 0; i < n; i++) { h ^= (unsigned)s[i] * 2654435761u + (unsigned)i; h *= 1099511628211ULL; } return h ^ n; }
static HE *hfind(int *s, int n, int create) {
    unsigned long long h = hsh(s, n); HE *e = HT[h & (HTS - 1)];
    for (; e; e = e->next) if (e->h == h && e->n == n && !memcmp(e->lits, s, sizeof(int) * n)) return e;
    if (!create) return NULL;
    e = calloc(1, sizeof(HE)); e->h = h; e->n = n; e->lits = malloc(sizeof(int) * (n ? n : 1)); memcpy(e->lits, s, sizeof(int) * n);
    e->next = HT[h & (HTS - 1)]; HT[h & (HTS - 1)] = e; return e;
}
static int sortedset(int *in, int n, int *out) { memcpy(out, in, sizeof(int) * n); qsort(out, n, sizeof(int), cmpi); int m = 0; for (int i = 0; i < n; i++) if (!m || out[m - 1] != out[i]) out[m++] = out[i]; return m; }
static int *tmp;
static void addcl(int *lits, int n) {
    /* dedupe preserving first occurrence order (dict.fromkeys) */
    int *c = malloc(sizeof(int) * (n ? n : 1)); int m = 0;
    for (int i = 0; i < n; i++) { int d = 0; for (int j = 0; j < m; j++) if (c[j] == lits[i]) { d = 1; break; } if (!d) c[m++] = lits[i]; }
    if (nC == capC) { capC = capC ? 2 * capC : 1024; C = realloc(C, sizeof(Cl) * capC); }
    int id = nC++; C[id].l = c; C[id].n = m; C[id].alive = 1;
    int k = sortedset(c, m, tmp); vpush(&hfind(tmp, k, 1)->ids, id);
    if (m == 1) vpush(&units, id);
    else if (m >= 2) { vpush(&W[li(c[0])], id); vpush(&W[li(c[1])], id); }
}
static void delcl(int *lits, int n) {
    int k = sortedset(lits, n, tmp); HE *e = hfind(tmp, k, 0);
    if (!e || !e->ids.n) return;
    int id = e->ids.a[--e->ids.n]; C[id].alive = 0;
    if (C[id].n == 1) { for (int i = 0; i < units.n; i++) if (units.a[i] == id) { memmove(units.a + i, units.a + i + 1, sizeof(int) * (units.n - i - 1)); units.n--; break; } }
}
static inline int assign(int l) { if (val[li(-l)]) return 0; if (!val[li(l)]) { val[li(l)] = 1; trail[ntr++] = l; } return 1; }
static void reset(void) { for (int i = 0; i < ntr; i++) val[li(trail[i])] = 0; ntr = 0; }
/* returns 1 on conflict */
static int propagate(int *as, int na) {
    int conf = 0;
    for (int i = 0; i < na && !conf; i++) if (!assign(as[i])) conf = 1;
    for (int i = 0; i < units.n && !conf; i++) if (!assign(C[units.a[i]].l[0])) conf = 1;
    int i = 0;
    while (!conf && i < ntr) {
        int l = trail[i++], fl = -l; Vec *wl = &W[li(fl)]; int j = 0;
        while (j < wl->n) {
            int cid = wl->a[j]; Cl *c = &C[cid];
            if (!c->alive) { wl->a[j] = wl->a[--wl->n]; continue; }
            if (c->l[0] == fl) { int t = c->l[0]; c->l[0] = c->l[1]; c->l[1] = t; }
            if (c->l[1] != fl) { wl->a[j] = wl->a[--wl->n]; continue; }
            if (val[li(c->l[0])]) { j++; continue; }
            int found = 0;
            for (int k = 2; k < c->n; k++) if (!val[li(-c->l[k])]) {
                int t = c->l[1]; c->l[1] = c->l[k]; c->l[k] = t;
                vpush(&W[li(c->l[1])], cid); wl = &W[li(fl)]; wl->a[j] = wl->a[--wl->n]; found = 1; break; }
            if (found) continue;
            if (val[li(-c->l[0])]) { conf = 1; break; }
            if (!assign(c->l[0])) { conf = 1; break; }
            j++;
        }
    }
    reset(); return conf;
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r"); if (!f) { puts("FAIL io"); return 2; }
    if (fscanf(f, " p %d", &NV) != 1) { puts("FAIL hdr"); return 2; }
    W = calloc(2 * NV + 4, sizeof(Vec)); val = calloc(2 * NV + 4, 1); trail = malloc(sizeof(int) * (2 * NV + 4));
    HT = calloc(HTS, sizeof(HE *)); tmp = malloc(sizeof(int) * 1000000);
    int *buf = malloc(sizeof(int) * 1000000); int n = 0; char tok[64]; int inproof = 0, isdel = 0; long lem = 0;
    while (fscanf(f, "%63s", tok) == 1) {
        if (!strcmp(tok, "proof")) { inproof = 1; continue; }
        if (!strcmp(tok, "d")) { isdel = 1; continue; }
        int x = atoi(tok);
        if (x) { if (abs(x) > NV) { puts("FAIL var"); return 2; } buf[n++] = x; continue; }
        if (!inproof) { if (n == 0) { puts("OK"); return 0; } addcl(buf, n); }
        else if (isdel) delcl(buf, n);
        else {
            lem++;
            for (int i = 0; i < n; i++) tmp[500000 + i] = -buf[i];
            if (!propagate(tmp + 500000, n)) { printf("FAIL %ld\n", lem); return 1; }
            if (n == 0) { puts("OK"); return 0; }
            addcl(buf, n);
        }
        n = 0; isdel = 0;
    }
    if (propagate(NULL, 0)) { puts("OK"); return 0; }
    puts("FAIL end"); return 1;
}
