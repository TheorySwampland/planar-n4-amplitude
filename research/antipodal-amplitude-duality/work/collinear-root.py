"""Exact strict-collinear algebraic root reduction, without a QFT residue claim."""

import json
import sympy as sp


def triangle(a, b, c):
    return a*a + b*b + c*c - 2*a*b - 2*a*c - 2*b*c


def main():
    u, v, z, t = sp.symbols("u v z t")
    w = 1-u-v
    us = [u, z*v, 0, (1-z)*w]
    vs = [u+z*(1-u), v, w, 1-z*(1-u)]
    a, b, c = (v+w)**2, 2*(u*w-v), (1-w)**2
    z_of_t = (2*(1-w)*t-b)/(a-t*t)
    y_of_t = 1-w+t*z_of_t
    t0, t1 = (u*w-v)/(1-w), w-v
    residuals = {
        "r1_square": triangle(us[1], us[3], 1)-(a*z*z+b*z+c),
        "r2_square": triangle(us[2], us[0], 1)-(1-u)**2,
        "sigma1_square": triangle(us[0]*us[3], us[1]*us[2], vs[0]*vs[2])-(z*w)**2,
        "sigma2_square": triangle(us[1]*us[0], us[2]*us[3], vs[1]*vs[3])-((1-z)*v)**2,
        "discriminant": b*b-4*a*c+16*u*v*w,
        "rational_conic": y_of_t*y_of_t-(a*z_of_t*z_of_t+b*z_of_t+c),
        "left_endpoint": z_of_t.subs(t,t0),
        "right_endpoint": z_of_t.subs(t,t1)-1,
        "endpoint_separation": t1-t0-2*v*w/(1-w),
        "lower_pole_separation": t0+(v+w)-2*u*w/(1-w),
        "upper_pole_separation": (v+w)-t0-2*v/(1-w),
    }
    residuals = {name: sp.factor(value) for name, value in residuals.items()}
    if any(value != 0 for value in residuals.values()):
        raise ValueError(residuals)
    print(json.dumps({name: str(value) for name, value in residuals.items()}, indent=2))


if __name__ == "__main__":
    main()
