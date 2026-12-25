/* The edge of chaos for the rotation number of Cedra: Greene's residue in quadruple precision.
 *
 * Author: Olivier Cedrati. License: CC BY-NC 4.0. https://github.com/cedrati/cedra
 *
 * Standard map: y' = y - K/(2 pi) sin(2 pi x), x' = x + y'. For a rational p/q, the program follows the
 * periodic orbit of rotation number p/q that starts on x = 0, and gives the strength K at which its residue
 * reaches the target (1/4 by default). Double precision is not enough beyond q = 1000: see the note.
 *
 * gcc -O3 cedra_chaos.c -o cedra_chaos -lquadmath
 * ./cedra_chaos 29 47 ; ./cedra_chaos 849 1376 ; ./cedra_chaos 610 987 0.05
 */
#include <quadmath.h>
#include <stdio.h>
#include <stdlib.h>
typedef __float128 Q;

/* half a period from (0, y): f = 0 when the orbit is periodic, d = df/dy */
static void half(Q y, Q K, int p, int q, Q *f, Q *d) {
    Q x = 0, xp = 0, dx = 0, dxp = 0, dy = 1, k = K / (2 * M_PIq), s, c;
    for (int i = 0; i < (q + 1) / 2; i++) {
        xp = x; dxp = dx;
        sincosq(2 * M_PIq * x, &s, &c);
        y -= k * s; dy -= K * c * dx; x += y; dx += dy;
    }
    if (q % 2) { *f = x + xp - p; *d = dx + dxp; } else { *f = x - (Q)p / 2; *d = dx; }
}

static int solve(Q *y, Q K, int p, int q) {
    for (int i = 0; i < 12; i++) {
        Q f, d; half(*y, K, p, q, &f, &d); *y -= f / d;
        if (fabsq(f / d) < 1e-29Q) return 1;
    }
    return 0;
}

static Q residue(Q y, Q K, int q) {
    Q x = 0, a = 1, b = 0, c = 0, d = 1, s, co;
    for (int i = 0; i < q; i++) {
        sincosq(2 * M_PIq * x, &s, &co);
        y -= K / (2 * M_PIq) * s;
        Q t = K * co; c -= t * a; d -= t * b; a += c; b += d; x += y;
    }
    return (2 - (a + d)) / 4;
}

int main(int n, char **v) {
    if (n < 3) { puts("usage: cedra_chaos p q [target]"); return 1; }
    int p = atoi(v[1]), q = atoi(v[2]), moved = 0;
    double target = n > 3 ? atof(v[3]) : 0.25;
    Q K = 0, y = (Q)p / q, K0 = 0, y0 = y, step = .02Q, last = 0;
    while (step > 1e-8Q && K < 1.2Q) {
        Q K1 = K + step, guess = moved ? y + (y - y0) * (K1 - K) / (K - K0) : y, y1 = guess;
        if (solve(&y1, K1, p, q) && fabsq(y1 - guess) < 0.2Q / ((Q)q * q)) {
            Q r = residue(y1, K1, q);
            int jump = last > 1e-12Q && (r > 30 * last || r < last / 2);   /* another orbit was caught */
            if (r > -1e-12Q && r <= target && !jump) {
                K0 = K; y0 = y; K = K1; y = y1; last = r; moved = 1;
                if (step < .01Q) step *= 1.5Q;
                continue;
            }
        }
        step /= 2;
    }
    printf("%d/%d: K = %.6f (residue %.4f)\n", p, q, (double)K, (double)last);
    return 0;
}
