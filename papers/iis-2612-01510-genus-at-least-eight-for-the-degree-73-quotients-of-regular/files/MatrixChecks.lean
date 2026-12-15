import Std

/-! Finite certificates for the branch triples of SL₃(8). Each entry in
    Mat is encoded in three bits, with the first digit in the low bits.
    No imported algebraic hierarchy and no native decision procedure. -/
set_option autoImplicit false
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
namespace Branch73

abbrev Mat := Nat

/-- Carryless product reduced by X³ + X + 1. -/
def gf (x y : Nat) : Nat :=
  let v := (x*(y%2)) ^^^ ((2*x)*((y/2)%2)) ^^^ ((4*x)*(y/4))
  (v%8) ^^^ (v/8) ^^^ (2*(v/8))

def entry (m : Mat) (k : Nat) := (m >>> (3*k)) % 8
def dot (a b : Mat) (i j : Nat) :=
  gf (entry a i) (entry b j) ^^^
  gf (entry a (i+1)) (entry b (j+3)) ^^^
  gf (entry a (i+2)) (entry b (j+6))

def mm (a b : Mat) : Mat :=
  dot a b 0 0 + 8*dot a b 0 1 + 64*dot a b 0 2 +
  512*dot a b 3 0 + 4096*dot a b 3 1 + 32768*dot a b 3 2 +
  262144*dot a b 6 0 + 2097152*dot a b 6 1 + 16777216*dot a b 6 2

def id3 : Mat := 16781313

def det (a : Mat) : Nat :=
  let u := entry a
  gf (u 0) ((gf (u 4) (u 8)) ^^^ (gf (u 5) (u 7))) ^^^
  gf (u 1) ((gf (u 3) (u 8)) ^^^ (gf (u 5) (u 6))) ^^^
  gf (u 2) ((gf (u 3) (u 7)) ^^^ (gf (u 4) (u 6)))

def tr (a : Mat) := entry a 0 ^^^ entry a 4 ^^^ entry a 8

def sq (a : Mat) := mm a a

/-- Exact order tests. For 63 check both proper maximal divisors. -/
def ord (a : Mat) (k : Nat) : Bool :=
  if k == 2 then a != id3 && sq a == id3 else
  if k == 3 then a != id3 && mm (sq a) a == id3 else
  if k == 4 then sq a != id3 && sq (sq a) == id3 else
  if k == 7 then a != id3 && mm (sq (sq a)) (mm a (sq a)) == id3 else
  if k == 9 then
    let t := mm a (sq a)
    t != id3 && mm t (sq t) == id3
  else if k == 14 then
    sq a != id3 && ordSeven a != id3 && sq (ordSeven a) == id3
  else if k == 21 then
    let t := ordSeven a
    t != id3 && mm a (sq a) != id3 && mm t (sq t) == id3
  else if k == 63 then
    let t := ordSeven a
    let w := mm t (sq t)
    let v := mm a (sq a)
    w != id3 && mm v (sq v) != id3 && mm w (sq w) == id3
  else if k == 73 then
    let t := sq (sq (sq a))
    a != id3 && mm (sq (sq (sq t))) (mm t a) == id3
  else false
where
  ordSeven (t : Mat) := mm (sq (sq t)) (mm t (sq t))

def signature (a ai : Mat) (k : Nat) : Bool :=
  a < 134217728 && ai < 134217728 && mm a ai == id3 &&
  det a == 1 && ord a (k/64) && tr a == (k/8)%8 && tr ai == k%8

/-- False denotes x and true denotes y. -/
def word (x y : Mat) (w : List Bool) :=
  w.foldl (fun m b => mm m (if b then y else x)) id3

def triple (x xi y yi z zi : Mat) (a b c : Nat)
    (w4 w63 w73 : List Bool) (r s t : Nat) : Bool :=
  signature x xi a && signature y yi b && signature z zi c &&
  mm x y == zi &&
  ord (word x y w4) 4 && ord (word x y w63) 63 && ord (word x y w73) 73 &&
  ord (mm x yi) r && ord (mm y zi) s && ord (mm z xi) t

def split (x xi y yi h hi : Mat) (a b k : Nat) : Bool :=
  signature x xi a && signature y yi b && h < 134217728 && hi < 134217728 &&
  mm h hi == id3 && ord (mm x (mm h (mm y hi))) k

theorem sylow_index_test :
    ((List.range 897).filter (fun j => j > 0 && 896 % j == 0 &&
      (j % 73 == 1 || j % 73 == 3))) = [1] := by decide +kernel

-- BEGIN GENERATED
-- 001100010 731054612 257153636
theorem base_1 : triple 2097728 294920 37376095 114080445 108647402 77643406 192 192 265
    [false,true] [false,false,true] [false,false,true,false,false,true,false,true,true] 63 63 63 = true := by decide +kernel

-- 001100010 127053014 014304501
theorem base_2 : triple 2097728 294920 69325265 86097953 18220808 61055752 192 192 265
    [false,true] [false,false,true,false,false,true,true,false,true] [false,false,true] 73 73 73 = true := by decide +kernel

-- 001100010 667316146 533075763
theorem base_3 : triple 2097728 294920 109516790 125329243 64942301 103804321 192 265 265
    [true] [false,false,true] [false,true,true] 63 73 63 = true := by decide +kernel

-- 001100010 464546101 446730546
theorem base_4 : triple 2097728 294920 17255220 97748788 110378916 110520385 192 265 265
    [true] [false,false,true,false,false,true,true] [false,true,true] 21 73 21 = true := by decide +kernel

-- 001101011 023032122 122123132
theorem base_5 : triple 18907712 295433 38088912 4994130 40215185 2392721 265 265 265
    [false] [false,false,false,true,false,false,true,true] [false,false,false,true,false,false,true,false,true,true] 9 9 9 = true := by decide +kernel

-- 001101011 432644251 062450304
theorem base_6 : triple 18907712 295433 27937948 125864726 67918000 87157866 265 265 265
    [false] [false,false,false,true,false,false,true] [false,false,true] 73 73 73 = true := by decide +kernel

-- 001100010 013126712 021362147
theorem base_7 : triple 2097728 294920 37692104 32615434 126182992 105222287 192 449 456
    [false,false,true,false,true,true,true,true,true,true] [false,true,true] [false,false,true,true] 14 63 14 = true := by decide +kernel

-- 001100010 277276135 774276011
theorem base_8 : triple 2097728 294920 90666490 2453479 19100991 116127065 192 449 456
    [false,true,false,true,true,true,true,false,true,true,true] [false,true,true,true] [false,false,true] 73 9 73 = true := by decide +kernel

-- 001101011 226040046 252707003
theorem base_9 : triple 18907712 295433 109068690 56652117 50564778 100689312 265 449 456
    [false] [false,false,true,true] [false,true,true,true] 7 9 7 = true := by decide +kernel

-- 001101011 076014461 645365541
theorem base_10 : triple 18907712 295433 30544312 3169772 26666854 99850356 265 449 456
    [false] [false,false,true] [false,true,true] 63 73 63 = true := by decide +kernel

-- 100020005 052221350 552333722
theorem base_11 : triple 83894273 33574913 11314344 27158093 39696045 15812776 502 466 484
    [false,false,false,true,false,false,true,false,true] [false,false,true] [false,true,true,true] 21 63 63 = true := by decide +kernel

-- 100020005 632106654 332610516
theorem base_12 : triple 83894273 33574913 79364766 55848051 104078491 49251486 502 466 484
    [false,false,false,true,true,false,false,true,true,true] [false,true,true,true] [false,false,false,false,true] 63 21 21 = true := by decide +kernel

-- 001103013 446057264 464651016
theorem base_13 : triple 52527680 296459 80466340 46439078 102817076 10016050 603 621 639
    [false,false,true,true,true,true,true] [false,false,false,true,true] [false,false,true] 63 73 73 = true := by decide +kernel

-- 001103013 067667633 033754132
theorem base_14 : triple 52527680 296459 58453488 38685211 40263384 41759454 603 621 639
    [false,false,false,false,false,true,false,true] [false,false,false,false,true] [false,true,true] 73 73 14 = true := by decide +kernel

-- 100410301 001101011 510201100
theorem genus_one_14_2_5 : triple 17569793 17569793 18907712 295433 295949 35816000 137 265 938
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100710201 001101011 610301100
theorem genus_one_14_3_6 : triple 17309185 17309185 18907712 295433 296462 52625984 137 265 947
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100610501 001101011 710401100
theorem genus_one_14_4_7 : triple 18095105 18095105 18907712 295433 296975 69435968 137 265 956
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100310401 001101011 210501100
theorem genus_one_14_5_2 : triple 17831425 17831425 18907712 295433 297482 86049344 137 265 917
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100210701 001101011 310601100
theorem genus_one_14_6_3 : triple 18617345 18617345 18907712 295433 297995 102859328 137 265 926
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100510601 001101011 410701100
theorem genus_one_14_7_4 : triple 18356737 18356737 18907712 295433 298508 119669312 137 265 935
    [true] [false,true,false,true,true] [false,true,false,true,false,true,true,true] 14 7 4 = true := by decide +kernel

-- 100310101 001100010 310101100
theorem genus_one_21_1_3 : triple 17044993 17044993 2097728 294920 295435 18973248 137 192 1369
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 100510101 001100010 510101100
theorem genus_one_21_1_5 : triple 17046017 17046017 2097728 294920 295437 19038784 137 192 1385
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 100710101 001100010 710101100
theorem genus_one_21_1_7 : triple 17047041 17047041 2097728 294920 295439 19104320 137 192 1401
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 100110301 001100010 110301100
theorem genus_one_21_3_1 : triple 17568257 17568257 2097728 294920 296457 52462144 137 192 1355
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 100110501 001100010 110501100
theorem genus_one_21_5_1 : triple 18092545 18092545 2097728 294920 297481 86016576 137 192 1357
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 100110701 001100010 110701100
theorem genus_one_21_7_1 : triple 18616833 18616833 2097728 294920 298505 119571008 137 192 1359
    [false,true,false,true,false,true,false,true,false,true,true,false,true,true,false,true,true,false,true,true] [false,true,false,true,false,true,false,true,false,true,true] [false,true,false,true,false,true,false,true,true] 21 21 3 = true := by decide +kernel

-- 110010001 110010001 600023403
theorem split_1 : split 16781321 16781321 16781321 16781321 51486726 101899267 137 137 4 = true := by decide +kernel

-- 110010001 001100010 514145175
theorem split_2 : split 16781321 16781321 2097728 294920 99009293 112943515 137 192 4 = true := by decide +kernel

-- 110010001 001101011 253131363
theorem split_3 : split 16781321 16781321 18907712 295433 63746794 19337241 137 265 4 = true := by decide +kernel

-- 001100010 001100010 640164341
theorem split_4 : split 2097728 294920 2097728 294920 26108454 126156760 192 192 4 = true := by decide +kernel

-- 001100010 001101011 756036400
theorem split_5 : split 2097728 294920 18907712 295433 1257903 133347264 192 265 4 = true := by decide +kernel

-- 001101011 001101011 746067424
theorem split_6 : split 18907712 295433 18907712 295433 72606119 116124128 265 265 4 = true := by decide +kernel

-- 100060003 100060003 212006020
theorem split_7 : split 50356225 100675585 50356225 100675585 4391050 6455773 484 484 2 = true := by decide +kernel

-- 100060003 100060003 254024027
theorem split_8 : split 50356225 100675585 50356225 100675585 121774378 113484053 484 484 3 = true := by decide +kernel

-- 100060003 100060003 726007034
theorem split_9 : split 50356225 100675585 50356225 100675585 73630103 8593508 484 484 4 = true := by decide +kernel

-- 001107017 001107017 356705542
theorem split_10 : split 119767616 298511 119767616 298511 43421611 100947426 639 639 2 = true := by decide +kernel

-- 001107017 001107017 371440012
theorem split_11 : split 119767616 298511 119767616 298511 35670139 37135209 639 639 3 = true := by decide +kernel

-- 001107017 001107017 124445406
theorem split_12 : split 119767616 298511 119767616 298511 101894417 98503529 639 639 4 = true := by decide +kernel

-- 200020007 500050004 676744375
theorem split_13 : split 117448706 67129349 67129349 117448706 99504062 39288185 508 487 4 = true := by decide +kernel

-- 400040003 700070006 713752423
theorem split_14 : split 50348036 100691975 100691975 50348036 55664335 114441368 478 499 4 = true := by decide +kernel

-- 300030002 600060005 207626352
theorem split_15 : split 33566723 83910662 83910662 33566723 45034946 97297620 469 490 4 = true := by decide +kernel

-- 001105012 510201100 715634153
theorem split_16 : split 35816000 295949 295949 35816000 61226319 121841722 917 938 4 = true := by decide +kernel

-- 121507212 755402551 615512511
theorem split_17 : split 36407889 28641647 28641647 36407889 20257614 113256286 926 947 4 = true := by decide +kernel

-- 123706236 127304275 106231717
theorem split_18 : split 107679441 99223505 99223505 107679441 121419137 29433745 956 935 4 = true := by decide +kernel

-- 001103011 310101100 155444450
theorem split_19 : split 18973248 295435 295435 18973248 11684201 43349031 1355 1369 4 = true := by decide +kernel

-- 011032112 431210310 467435700
theorem split_20 : split 35991624 2888796 2888796 35991624 2013684 63961856 1357 1385 4 = true := by decide +kernel

-- 120272207 354172543 115313567
theorem split_21 : split 118060049 60125995 60125995 118060049 131438409 25888467 1359 1401 4 = true := by decide +kernel

-- 001103010 310001100 613221573
theorem split_22 : split 2196032 294923 294923 2196032 66364622 128481709 4035 4056 4 = true := by decide +kernel

-- 010031103 531100310 270437003
theorem split_23 : split 50638856 2884189 2884189 50638856 50575418 100908303 4037 4072 4 = true := by decide +kernel

-- 031150315 755531553 705774431
theorem split_24 : split 86790744 62176111 62176111 86790744 24280903 44691208 4039 4088 4 = true := by decide +kernel

-- 315505150 775553755 754721213
theorem split_25 : split 10914635 96328575 96328575 10914635 52997935 42627331 4063 4091 4 = true := by decide +kernel

-- 541127412 323357235 773262337
theorem split_26 : split 36938341 90953427 90953427 36938341 124609791 35093756 4075 4061 4 = true := by decide +kernel

-- 412277127 632235323 351356713
theorem split_27 : split 122156172 55489694 55489694 122156172 54482539 9660006 4070 4084 4 = true := by decide +kernel

-- 277705770 636632363 512721630
theorem split_28 : split 16683002 63782302 63782302 16683002 7909005 49038545 4054 4082 4 = true := by decide +kernel

-- 470067706 243351435 255335516
theorem split_29 : split 102752316 91281122 91281122 102752316 104249194 109708111 4066 4052 4 = true := by decide +kernel

-- 706671067 524435243 233622445
theorem split_30 : split 130088327 59422997 59422997 130088327 93400282 24965172 4093 4079 4 = true := by decide +kernel

-- 001102010 210001100 257703573
theorem split_31 : split 2163264 294922 294922 2163264 66424810 127438572 4674 4688 4 = true := by decide +kernel

-- 010021102 421100210 313757610
theorem split_32 : split 33857544 2622036 2622036 33857544 3923659 61872351 4676 4704 4 = true := by decide +kernel

-- 102214021 242210421 307752173
theorem split_33 : split 21107841 22025378 22025378 21107841 65363907 108343676 4682 4689 4 = true := by decide +kernel

-- 021140214 624421242 400476662
theorem split_34 : split 69747280 42510614 42510614 69747280 47937540 27701767 4678 4720 4 = true := by decide +kernel

-- 214402140 362242624 215411437
theorem split_35 : split 8718602 72959155 72959155 8718602 124819786 53505698 4691 4698 4 = true := by decide +kernel

-- 140024402 436624362 060534766
theorem split_36 : split 34742305 47066524 47066524 34742305 115227184 131073694 4684 4705 4 = true := by decide +kernel

-- 402244024 543362436 661636262
theorem split_37 : split 71451780 108095205 108095205 71451780 46873718 62017612 4709 4716 4 = true := by decide +kernel

-- 417764176 350025502 006144242
theorem split_38 : split 115765196 35037227 35037227 115765196 42615680 933814 4707 4700 4 = true := by decide +kernel

-- 176640764 635502350 167523436
theorem split_39 : split 81546681 11340638 11340638 81546681 108112881 126825029 4686 4721 4 = true := by decide +kernel

-- 764405640 263350635 265232666
theorem split_40 : split 10127671 91772658 91772658 10127671 114898290 131272892 4730 4695 4 = true := by decide +kernel

-- 640054405 726635263 233305143
theorem split_41 : split 85086246 63618455 63618455 85086246 59147994 67879414 4727 4734 4 = true := by decide +kernel

-- 661114611 574404740 423376410
theorem split_42 : split 20583030 10357053 10357053 20583030 3372756 113536995 4725 4718 4 = true := by decide +kernel

end Branch73
