(********************************************************************)
(*                                                                  *)
(*  Ancillary file to                                               *)
(*  "A Two-Loop Four-Point Form Factor at Function Level"           *)
(*  by L. J. Dixon and Shuo Xin                                     *)
(*  arXiv:2411.01571                                                *)
(*                                                                  *)
(*  This file contains the 93 a-letters of the alphabet that        *)
(*  describes 2 loop 4 gluon form factor in terms of kinematic      *)
(*  variables u1, u2, u3, v1, v2                                    *)
(*                                                                  *)
(********************************************************************)

aletters = {a1 -> Log[u1], a2 -> Log[u2], a3 -> Log[u3], 
     a4 -> Log[1 + u2 - v1 - v2], a5 -> Log[v1], a6 -> Log[v2], 
     a7 -> Log[1 - u1 + u3 - v2], a8 -> Log[1 + u1 - u3 - v1], 
     a9 -> Log[1 - v1], a10 -> Log[1 - v2], a11 -> Log[u1 - u3 + v2], 
     a12 -> Log[-u1 + u3 + v1], a13 -> Log[u1 - v1], a14 -> Log[u2 - v2], 
     a15 -> Log[-1 + u1 + v2], a16 -> Log[-u1 + u2 + u3 - v2], 
     a17 -> Log[-1 + u3 + v1], a18 -> Log[u2 - v1], a19 -> Log[u3 - v2], 
     a20 -> Log[u1 + u2 - u3 - v1], a21 -> Log[u1 + u2 - v1], 
     a22 -> Log[u2 + u3 - v2], a23 -> Log[u1 - v1 - u1*v1 + u3*v1 + v1^2], 
     a24 -> Log[u2 - v1*v2], a25 -> Log[u3 - v2 + u1*v2 - u3*v2 + v2^2], 
     a26 -> Log[u1^2 + u2 - 2*u1*u3 + u3^2 - u1*v1 + u3*v1 + u1*v2 - u3*v2 - 
        v1*v2], a27 -> Log[u1 - v1 + u3*v1], 
     a28 -> Log[u2 + u2*v2 - v1*v2 - v2^2], 
     a29 -> Log[-1 + 2*u1 - u1^2 + u1*u3 + v2 - u1*v2], 
     a30 -> Log[-u1 + 2*u2 + u1*u2 + u3 - u2*u3 - u2*v1 - v2], 
     a31 -> Log[-1 + 2*u3 + u1*u3 - u3^2 + v1 - u3*v1], 
     a32 -> Log[u2 + u2*v1 - v1^2 - v1*v2], a33 -> Log[u3 - v2 + u1*v2], 
     a34 -> Log[u1 + 2*u2 - u1*u2 - u3 + u2*u3 - v1 - u2*v2], 
     a35 -> Log[-1 + u1 + u3 + v1 - u1*v1], a36 -> Log[2*u2 - v1 - u2*v2], 
     a37 -> Log[u3 + u1*u3 - u3^2 - v2 + u3*v2], 
     a38 -> Log[u2 - u1*u2 + u2*u3 + u1*v1 + u2*v1 - u3*v1 - v1^2 + u1*v2 - 
        u3*v2 - v1*v2], a39 -> Log[u1 - u1^2 + u1*u3 - v1 + u1*v1], 
     a40 -> Log[2*u2 - u2*v1 - v2], a41 -> Log[-1 + u1 + u3 + v2 - u3*v2], 
     a42 -> Log[u2 + u1*u2 - u2*u3 - u1*v1 + u3*v1 - u1*v2 + u2*v2 + u3*v2 - 
        v1*v2 - v2^2], a43 -> Log[u1 + u2 - u1*v1 + u3*v1 - v1*v2], 
     a44 -> Log[u2 + u3 + u1*v2 - u3*v2 - v1*v2], 
     a45 -> Log[-4*u2 + v1^2 + 2*v1*v2 + v2^2], 
     a46 -> Log[1 - 2*u1 + u1^2 - 2*u3 - 2*u1*u3 + u3^2], 
     a47 -> Log[u3 + u2*u3 - u3*v1 - v2 + u1*v2 + v1*v2 - u1*v1*v2], 
     a48 -> Log[u1 + 2*u2 - u1*u2 + 2*u2*u3 - v1 - u3*v1 - u1*v2 - 3*u2*v2 + 
        u1*u2*v2 - u2*u3*v2 + v1*v2 + u2*v2^2], 
     a49 -> Log[u1*u2 + u3 + 2*u1*u3 + u1^2*u3 - 2*u3^2 - 2*u1*u3^2 + u3^3 - 
        u3*v1 - u1*u3*v1 + u3^2*v1 - v2 - u1*v2 + 2*u3*v2 + u1*u3*v2 - 
        u3^2*v2 + v1*v2 - u3*v1*v2], 
     a50 -> Log[u2*u3 + u2*v1 - u1*u2*v1 + u2*u3*v1 + u1*v1^2 + u2*v1^2 - 
        u3*v1^2 - v1^3 + u1*v1*v2 - u3*v1*v2 - v1^2*v2], 
     a51 -> Log[u1*u2 + u2*v2 + u1*u2*v2 - u2*u3*v2 - u1*v1*v2 + u3*v1*v2 - 
        u1*v2^2 + u2*v2^2 + u3*v2^2 - v1*v2^2 - v2^3], 
     a52 -> Log[u1 - 2*u1^2 + u1^3 + 2*u1*u3 - 2*u1^2*u3 + u2*u3 + u1*u3^2 - 
        v1 + 2*u1*v1 - u1^2*v1 - u3*v1 + u1*u3*v1 - u1*v2 + u1^2*v2 - 
        u1*u3*v2 + v1*v2 - u1*v1*v2], 
     a53 -> Log[2*u2 + 2*u1*u2 + u3 - u2*u3 - 3*u2*v1 - u1*u2*v1 - u3*v1 + 
        u2*u3*v1 + u2*v1^2 - v2 - u1*v2 + v1*v2], 
     a54 -> Log[u1 + u1*u2 - v1 + u3*v1 - u1*v2 + v1*v2 - u3*v1*v2], 
     a55 -> Log[u1^2 + 2*u1^2*u2 + u1^2*u2^2 - 2*u1*u2*u3 - 2*u1*u2^2*u3 + 
        u2^2*u3^2 - 2*u1*v1 - 2*u1*u2*v1 - 2*u1*u3*v1 - 2*u2*u3*v1 + 
        2*u1*u2*u3*v1 - 2*u2*u3^2*v1 + v1^2 + 2*u3*v1^2 + u3^2*v1^2 - 
        2*u1^2*v2 - 2*u1^2*u2*v2 + 2*u1*u2*u3*v2 + 4*u1*v1*v2 + 
        2*u1*u2*v1*v2 + 2*u1*u3*v1*v2 + 2*u2*u3*v1*v2 - 2*v1^2*v2 - 
        2*u3*v1^2*v2 + u1^2*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2], 
     a56 -> Log[u1^2*u2^2 - 2*u1*u2*u3 - 2*u1*u2^2*u3 + u3^2 + 2*u2*u3^2 + 
        u2^2*u3^2 + 2*u1*u2*u3*v1 - 2*u3^2*v1 - 2*u2*u3^2*v1 + u3^2*v1^2 - 
        2*u1*u2*v2 - 2*u1^2*u2*v2 - 2*u3*v2 - 2*u1*u3*v2 - 2*u2*u3*v2 + 
        2*u1*u2*u3*v2 + 2*u1*u2*v1*v2 + 4*u3*v1*v2 + 2*u1*u3*v1*v2 + 
        2*u2*u3*v1*v2 - 2*u3*v1^2*v2 + v2^2 + 2*u1*v2^2 + u1^2*v2^2 - 
        2*v1*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2], 
     a57 -> -Log[1 - sqrt1b - u1 + u3] + Log[1 + sqrt1b - u1 + u3], 
     a58 -> -Log[1 - sqrt1b + u1 - u3] + Log[1 + sqrt1b + u1 - u3], 
     a59 -> -Log[-sqrt1a + v1 + v2] + Log[sqrt1a + v1 + v2], 
     a60 -> -Log[2 - sqrt1a - v1 - v2] + Log[2 + sqrt1a - v1 - v2], 
     a61 -> -Log[1 - sqrt1b - u1 + u3 - 2*v2] + 
       Log[1 + sqrt1b - u1 + u3 - 2*v2], 
     a62 -> -Log[1 - sqrt1b + u1 - u3 - 2*v1] + 
       Log[1 + sqrt1b + u1 - u3 - 2*v1], a63 -> -Log[-sqrt1a + v1 - v2] + 
       Log[sqrt1a + v1 - v2], a64 -> -Log[-sqrt1a - 2*u1 + 2*u3 + v1 - v2] + 
       Log[sqrt1a - 2*u1 + 2*u3 + v1 - v2], 
     a65 -> -Log[-sqrt2a + u1 + u1*u2 - u2*u3 - v1 + u3*v1 - u1*v2 + v1*v2] + 
       Log[sqrt2a + u1 + u1*u2 - u2*u3 - v1 + u3*v1 - u1*v2 + v1*v2], 
     a66 -> -Log[-sqrt2a + u1 + u1*u2 - u2*u3 - v1 - 2*u1*v1 - 2*u2*v1 + 
          u3*v1 + 2*v1^2 - u1*v2 + v1*v2] + Log[sqrt2a + u1 + u1*u2 - u2*u3 - 
         v1 - 2*u1*v1 - 2*u2*v1 + u3*v1 + 2*v1^2 - u1*v2 + v1*v2], 
     a67 -> -Log[-sqrt2a + u1 + 2*u2 - u1*u2 + u2*u3 - v1 - u3*v1 - u1*v2 - 
          2*u2*v2 + v1*v2] + Log[sqrt2a + u1 + 2*u2 - u1*u2 + u2*u3 - v1 - 
         u3*v1 - u1*v2 - 2*u2*v2 + v1*v2], 
     a68 -> -Log[-sqrt2a + u1 - 2*u1^2 - u1*u2 + 2*u1*u3 + u2*u3 - v1 + 
          2*u1*v1 - u3*v1 - u1*v2 + v1*v2] + 
       Log[sqrt2a + u1 - 2*u1^2 - u1*u2 + 2*u1*u3 + u2*u3 - v1 + 2*u1*v1 - 
         u3*v1 - u1*v2 + v1*v2], 
     a69 -> -Log[-sqrt2b + u1*u2 - u3 - u2*u3 + u3*v1 + v2 - u1*v2 - v1*v2] + 
       Log[sqrt2b + u1*u2 - u3 - u2*u3 + u3*v1 + v2 - u1*v2 - v1*v2], 
     a70 -> -Log[-sqrt2b + 2*u2 + u1*u2 + u3 - u2*u3 - 2*u2*v1 - u3*v1 - v2 - 
          u1*v2 + v1*v2] + Log[sqrt2b + 2*u2 + u1*u2 + u3 - u2*u3 - 2*u2*v1 - 
         u3*v1 - v2 - u1*v2 + v1*v2], 
     a71 -> -Log[-sqrt2b + u1*u2 - u3 - u2*u3 + u3*v1 + v2 - u1*v2 + 
          2*u2*v2 + 2*u3*v2 - v1*v2 - 2*v2^2] + 
       Log[sqrt2b + u1*u2 - u3 - u2*u3 + u3*v1 + v2 - u1*v2 + 2*u2*v2 + 
         2*u3*v2 - v1*v2 - 2*v2^2], 
     a72 -> -Log[-sqrt2b + u1*u2 + u3 + 2*u1*u3 - u2*u3 - 2*u3^2 - u3*v1 - 
          v2 - u1*v2 + 2*u3*v2 + v1*v2] + Log[sqrt2b + u1*u2 + u3 + 2*u1*u3 - 
         u2*u3 - 2*u3^2 - u3*v1 - v2 - u1*v2 + 2*u3*v2 + v1*v2], 
     a73 -> Log[u2^2 - 2*u1*u2^2 + u1^2*u2^2 - 4*u1*u2*u3 - 2*u2^2*u3 - 
        2*u1*u2^2*u3 + u2^2*u3^2 + 2*u2*u3*v1 + 2*u1*u2*u3*v1 - 
        2*u2*u3^2*v1 + u3^2*v1^2 + 2*u1*u2*v2 - 2*u1^2*u2*v2 + 
        2*u1*u2*u3*v2 - 2*u2*v1*v2 + 2*u1*u2*v1*v2 + 2*u1*u3*v1*v2 + 
        2*u2*u3*v1*v2 - 2*u3*v1^2*v2 + u1^2*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2], 
     a74 -> -Log[-sqrt3 + 2*u1 + u2 + u1*u2 - u2*u3 - 2*v1 + u3*v1 - u1*v2 + 
          v1*v2] + Log[sqrt3 + 2*u1 + u2 + u1*u2 - u2*u3 - 2*v1 + u3*v1 - 
         u1*v2 + v1*v2], a75 -> 
      -Log[-sqrt3 + u2 - u1*u2 + u2*u3 + 2*u1*v1 + 2*u2*v1 - u3*v1 - 2*v1^2 + 
          u1*v2 - v1*v2] + Log[sqrt3 + u2 - u1*u2 + u2*u3 + 2*u1*v1 + 
         2*u2*v1 - u3*v1 - 2*v1^2 + u1*v2 - v1*v2], 
     a76 -> -Log[-sqrt3 + u2 + u1*u2 - u2*u3 + u3*v1 + u1*v2 - v1*v2] + 
       Log[sqrt3 + u2 + u1*u2 - u2*u3 + u3*v1 + u1*v2 - v1*v2], 
     a77 -> -Log[-sqrt3 + u2 + u1*u2 - u2*u3 + u3*v1 - u1*v2 - v1*v2] + 
       Log[sqrt3 + u2 + u1*u2 - u2*u3 + u3*v1 - u1*v2 - v1*v2], 
     a78 -> -Log[-sqrt3 + u2 - u1*u2 + u2*u3 - u3*v1 - u1*v2 - 2*u2*v2 + 
          v1*v2] + Log[sqrt3 + u2 - u1*u2 + u2*u3 - u3*v1 - u1*v2 - 2*u2*v2 + 
         v1*v2], a79 -> -Log[-sqrt3 + 2*u1 + 3*u2 - u1*u2 + u2*u3 - 2*v1 - 
          u3*v1 - u1*v2 - 2*u2*v2 + v1*v2] + 
       Log[sqrt3 + 2*u1 + 3*u2 - u1*u2 + u2*u3 - 2*v1 - u3*v1 - u1*v2 - 
         2*u2*v2 + v1*v2], 
     a80 -> -Log[-sqrt3 + u2 - u1*u2 + 2*u3 + u2*u3 - u3*v1 - 2*v2 + u1*v2 + 
          v1*v2] + Log[sqrt3 + u2 - u1*u2 + 2*u3 + u2*u3 - u3*v1 - 2*v2 + 
         u1*v2 + v1*v2], a81 -> 
      -Log[-sqrt3 + 2*u1 - 2*u1^2 + u2 - u1*u2 + 2*u1*u3 + u2*u3 - 2*v1 + 
          2*u1*v1 - u3*v1 - u1*v2 + v1*v2] + Log[sqrt3 + 2*u1 - 2*u1^2 + u2 - 
         u1*u2 + 2*u1*u3 + u2*u3 - 2*v1 + 2*u1*v1 - u3*v1 - u1*v2 + v1*v2], 
     a82 -> -Log[-sqrt3 + 3*u2 + u1*u2 + 2*u3 - u2*u3 - 2*u2*v1 - u3*v1 - 
          2*v2 - u1*v2 + v1*v2] + Log[sqrt3 + 3*u2 + u1*u2 + 2*u3 - u2*u3 - 
         2*u2*v1 - u3*v1 - 2*v2 - u1*v2 + v1*v2], 
     a83 -> -Log[-sqrt3 + u2 + u1*u2 - u2*u3 + u3*v1 - u1*v2 + 2*u2*v2 + 
          2*u3*v2 - v1*v2 - 2*v2^2] + Log[sqrt3 + u2 + u1*u2 - u2*u3 + 
         u3*v1 - u1*v2 + 2*u2*v2 + 2*u3*v2 - v1*v2 - 2*v2^2], 
     a84 -> -Log[-sqrt3 + u2 + u1*u2 + 2*u3 + 2*u1*u3 - u2*u3 - 2*u3^2 - 
          u3*v1 - 2*v2 - u1*v2 + 2*u3*v2 + v1*v2] + 
       Log[sqrt3 + u2 + u1*u2 + 2*u3 + 2*u1*u3 - u2*u3 - 2*u3^2 - u3*v1 - 
         2*v2 - u1*v2 + 2*u3*v2 + v1*v2], 
     a85 -> -Log[-(sqrt2b*sqrt3) + u1*u2^2 - u1^2*u2^2 + u2*u3 + 3*u1*u2*u3 + 
          u2^2*u3 + 2*u1*u2^2*u3 - u2*u3^2 - u2^2*u3^2 - u2*u3*v1 - 
          2*u1*u2*u3*v1 + u3^2*v1 + 2*u2*u3^2*v1 - u3^2*v1^2 - u2*v2 + 
          2*u1^2*u2*v2 + u1*u3*v2 + u2*u3*v2 - 2*u1*u2*u3*v2 + u2*v1*v2 - 
          2*u1*u2*v1*v2 - 2*u3*v1*v2 - 2*u1*u3*v1*v2 - 2*u2*u3*v1*v2 + 
          2*u3*v1^2*v2 - u1*v2^2 - u1^2*v2^2 + v1*v2^2 + 2*u1*v1*v2^2 - 
          v1^2*v2^2] + Log[sqrt2b*sqrt3 + u1*u2^2 - u1^2*u2^2 + u2*u3 + 
         3*u1*u2*u3 + u2^2*u3 + 2*u1*u2^2*u3 - u2*u3^2 - u2^2*u3^2 - 
         u2*u3*v1 - 2*u1*u2*u3*v1 + u3^2*v1 + 2*u2*u3^2*v1 - u3^2*v1^2 - 
         u2*v2 + 2*u1^2*u2*v2 + u1*u3*v2 + u2*u3*v2 - 2*u1*u2*u3*v2 + 
         u2*v1*v2 - 2*u1*u2*v1*v2 - 2*u3*v1*v2 - 2*u1*u3*v1*v2 - 
         2*u2*u3*v1*v2 + 2*u3*v1^2*v2 - u1*v2^2 - u1^2*v2^2 + v1*v2^2 + 
         2*u1*v1*v2^2 - v1^2*v2^2], 
     a86 -> -Log[-sqrt3 + u2 - u1*u2 - u2*u3 + u3*v1 + u1*v2 - v1*v2] + 
       Log[sqrt3 + u2 - u1*u2 - u2*u3 + u3*v1 + u1*v2 - v1*v2], 
     a87 -> -Log[-sqrt3 + u2 - u1*u2 + u2*u3 + u3*v1 + u1*v2 - v1*v2] + 
       Log[sqrt3 + u2 - u1*u2 + u2*u3 + u3*v1 + u1*v2 - v1*v2], 
     a88 -> -Log[-sqrt3 + u2 - u1*u2 + u2*u3 - u3*v1 + u1*v2 - v1*v2] + 
       Log[sqrt3 + u2 - u1*u2 + u2*u3 - u3*v1 + u1*v2 - v1*v2], 
     a89 -> -Log[-sqrt3 + u2 + u1*u2 - u2*u3 - 2*u2*v1 - u3*v1 - u1*v2 + 
          v1*v2] + Log[sqrt3 + u2 + u1*u2 - u2*u3 - 2*u2*v1 - u3*v1 - u1*v2 + 
         v1*v2], a90 -> -Log[-(sqrt1b*sqrt3) + u2 - 2*u1*u2 + u1^2*u2 - 
          2*u1*u3 - 2*u2*u3 - 2*u1*u2*u3 + u2*u3^2 + u3*v1 + u1*u3*v1 - 
          u3^2*v1 + u1*v2 - u1^2*v2 + u1*u3*v2 - v1*v2 + u1*v1*v2 + 
          u3*v1*v2] + Log[sqrt1b*sqrt3 + u2 - 2*u1*u2 + u1^2*u2 - 2*u1*u3 - 
         2*u2*u3 - 2*u1*u2*u3 + u2*u3^2 + u3*v1 + u1*u3*v1 - u3^2*v1 + 
         u1*v2 - u1^2*v2 + u1*u3*v2 - v1*v2 + u1*v1*v2 + u3*v1*v2], 
     a91 -> -Log[-(sqrt1a*sqrt3) + 2*u1*u2 + 2*u2^2 + 2*u2*u3 - u2*v1 - 
          u1*u2*v1 + u2*u3*v1 - u3*v1^2 - u2*v2 + u1*u2*v2 - u2*u3*v2 - 
          u1*v1*v2 - 2*u2*v1*v2 - u3*v1*v2 + v1^2*v2 - u1*v2^2 + v1*v2^2] + 
       Log[sqrt1a*sqrt3 + 2*u1*u2 + 2*u2^2 + 2*u2*u3 - u2*v1 - u1*u2*v1 + 
         u2*u3*v1 - u3*v1^2 - u2*v2 + u1*u2*v2 - u2*u3*v2 - u1*v1*v2 - 
         2*u2*v1*v2 - u3*v1*v2 + v1^2*v2 - u1*v2^2 + v1*v2^2], 
     a92 -> -Log[-(sqrt2a*sqrt3) + u1*u2 - u1^2*u2 + u1*u2^2 - u1^2*u2^2 + 
          3*u1*u2*u3 + u2^2*u3 + 2*u1*u2^2*u3 - u2^2*u3^2 - u2*v1 + 
          u1*u2*v1 + u1*u3*v1 - 2*u1*u2*u3*v1 + 2*u2*u3^2*v1 - u3*v1^2 - 
          u3^2*v1^2 + u1^2*v2 - u1*u2*v2 + 2*u1^2*u2*v2 - 2*u1*u2*u3*v2 - 
          2*u1*v1*v2 + u2*v1*v2 - 2*u1*u2*v1*v2 - 2*u1*u3*v1*v2 - 
          2*u2*u3*v1*v2 + v1^2*v2 + 2*u3*v1^2*v2 - u1^2*v2^2 + 2*u1*v1*v2^2 - 
          v1^2*v2^2] + Log[sqrt2a*sqrt3 + u1*u2 - u1^2*u2 + u1*u2^2 - 
         u1^2*u2^2 + 3*u1*u2*u3 + u2^2*u3 + 2*u1*u2^2*u3 - u2^2*u3^2 - 
         u2*v1 + u1*u2*v1 + u1*u3*v1 - 2*u1*u2*u3*v1 + 2*u2*u3^2*v1 - 
         u3*v1^2 - u3^2*v1^2 + u1^2*v2 - u1*u2*v2 + 2*u1^2*u2*v2 - 
         2*u1*u2*u3*v2 - 2*u1*v1*v2 + u2*v1*v2 - 2*u1*u2*v1*v2 - 
         2*u1*u3*v1*v2 - 2*u2*u3*v1*v2 + v1^2*v2 + 2*u3*v1^2*v2 - u1^2*v2^2 + 
         2*u1*v1*v2^2 - v1^2*v2^2], 
     a93 -> -Log[sqrt3 + 2*u1^2 + u2 + u1*u2 - 2*u1*u3 - u2*u3 - 2*u1*v1 + 
          u3*v1 + u1*v2 - v1*v2] + Log[sqrt3 + u2 - u1*u2 - 2*u1*u3 + u2*u3 + 
         2*u3^2 + u3*v1 + u1*v2 - 2*u3*v2 - v1*v2] + 
       Log[sqrt3 - 2*u1^2 - u2 - u1*u2 + 2*u1*u3 + u2*u3 + 2*u1*v1 - u3*v1 - 
         u1*v2 + v1*v2] - Log[sqrt3 - u2 + u1*u2 + 2*u1*u3 - u2*u3 - 2*u3^2 - 
         u3*v1 - u1*v2 + 2*u3*v2 + v1*v2]}
 
fourPointRoots = {sqrt1a -> Sqrt[-4*u2 + v1^2 + 2*v1*v2 + v2^2], 
     sqrt1b -> Sqrt[1 - 2*u1 + u1^2 - 2*u3 - 2*u1*u3 + u3^2], 
     sqrt2a -> Sqrt[u1^2 + 2*u1^2*u2 + u1^2*u2^2 - 2*u1*u2*u3 - 
        2*u1*u2^2*u3 + u2^2*u3^2 - 2*u1*v1 - 2*u1*u2*v1 - 2*u1*u3*v1 - 
        2*u2*u3*v1 + 2*u1*u2*u3*v1 - 2*u2*u3^2*v1 + v1^2 + 2*u3*v1^2 + 
        u3^2*v1^2 - 2*u1^2*v2 - 2*u1^2*u2*v2 + 2*u1*u2*u3*v2 + 4*u1*v1*v2 + 
        2*u1*u2*v1*v2 + 2*u1*u3*v1*v2 + 2*u2*u3*v1*v2 - 2*v1^2*v2 - 
        2*u3*v1^2*v2 + u1^2*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2], 
     sqrt2b -> Sqrt[u1^2*u2^2 - 2*u1*u2*u3 - 2*u1*u2^2*u3 + u3^2 + 
        2*u2*u3^2 + u2^2*u3^2 + 2*u1*u2*u3*v1 - 2*u3^2*v1 - 2*u2*u3^2*v1 + 
        u3^2*v1^2 - 2*u1*u2*v2 - 2*u1^2*u2*v2 - 2*u3*v2 - 2*u1*u3*v2 - 
        2*u2*u3*v2 + 2*u1*u2*u3*v2 + 2*u1*u2*v1*v2 + 4*u3*v1*v2 + 
        2*u1*u3*v1*v2 + 2*u2*u3*v1*v2 - 2*u3*v1^2*v2 + v2^2 + 2*u1*v2^2 + 
        u1^2*v2^2 - 2*v1*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2], 
     sqrt3 -> Sqrt[u2^2 - 2*u1*u2^2 + u1^2*u2^2 - 4*u1*u2*u3 - 2*u2^2*u3 - 
        2*u1*u2^2*u3 + u2^2*u3^2 + 2*u2*u3*v1 + 2*u1*u2*u3*v1 - 
        2*u2*u3^2*v1 + u3^2*v1^2 + 2*u1*u2*v2 - 2*u1^2*u2*v2 + 
        2*u1*u2*u3*v2 - 2*u2*v1*v2 + 2*u1*u2*v1*v2 + 2*u1*u3*v1*v2 + 
        2*u2*u3*v1*v2 - 2*u3*v1^2*v2 + u1^2*v2^2 - 2*u1*v1*v2^2 + v1^2*v2^2]}
