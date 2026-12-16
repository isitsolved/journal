import Field8
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 8192
open Fano8
namespace Cubic
abbrev J := Fin 7
def atM (m : Nat) (i j : J) : F := F.elt (m >>> (3*(7*i.val+j.val)))
def check (l a b z mask : Nat) : Prop :=
  ∀ i j : J, (mask >>> j.val)%2=0 →
    (List.finRange 7).foldl (fun x k => x+atM l i k*(atM a k j + F.elt z*atM b k j)) (0:F)
      = if i=j then 1 else 0
def m70 : Nat := 0x7117e05aae1285a0494547b9543e953000001
def m71 : Nat := 0x772741b8c6126f208fd587117e169b8000001
theorem proof70 : check 0x1c98e359e50a3c807f108088463d09a000001 m70 0 0 0 := by unfold check; decide +kernel
theorem proof71 : check 0x602e801ad40298d0ae4e064ffc24435000001 m71 m70 0 0 := by unfold check; decide +kernel
theorem proof72 : check 0x67eb01ca281e8580a12803ba7000000 m71 m70 1 65 := by unfold check; decide +kernel
theorem proof73 : check 0x44fd214f270fa7a8f1d9c59a3c0fbf4000006 m71 m70 2 0 := by unfold check; decide +kernel
theorem proof74 : check 0x308ae00ae70a91e02c4d429f683f960000005 m71 m70 3 0 := by unfold check; decide +kernel
theorem proof75 : check 0x28d7420c900f22f848ecc74f7a10ee9000002 m71 m70 4 0 := by unfold check; decide +kernel
theorem proof76 : check 0x70240075d70119209e2404515407816000007 m71 m70 5 0 := by unfold check; decide +kernel
theorem proof77 : check 0x23e2c0dbef1ed7f89d9e82bff837ea4000004 m71 m70 6 0 := by unfold check; decide +kernel
theorem proof78 : check 0x7e61e3d30404bd80937bc11aee3c1f8000003 m71 m70 7 0 := by unfold check; decide +kernel
#print axioms proof70
#print axioms proof71
#print axioms proof72
#print axioms proof73
#print axioms proof74
#print axioms proof75
#print axioms proof76
#print axioms proof77
#print axioms proof78
def m90 : Nat := 0x4598140080435986125c1395e207f8000001
def m91 : Nat := 0x33a9808eb11bea30aa81c1c02021dc7000001
theorem proof90 : check 0x5119e006cb11f5106d53c130e43b5d1000001 m90 0 0 0 := by unfold check; decide +kernel
theorem proof91 : check 0x427140bf4207bbf0d69f811f8e12dbd000001 m91 m90 0 0 := by unfold check; decide +kernel
theorem proof92 : check 0x4629c1ab0202dc18b32b0102ec32737000000 m91 m90 1 1 := by unfold check; decide +kernel
theorem proof93 : check 0x2194e060ca1806484dc58425763a39f000006 m91 m90 2 0 := by unfold check; decide +kernel
theorem proof94 : check 0x2192000000181680419c020b2000005 m91 m90 3 80 := by unfold check; decide +kernel
theorem proof95 : check 0x4cc12347a50df70819b181904a0d3a8000002 m91 m90 4 0 := by unfold check; decide +kernel
theorem proof96 : check 0x2fef0396c81dd180ac720738e000007 m91 m90 5 64 := by unfold check; decide +kernel
theorem proof97 : check 0x14dc613cc00f55806d0c041b6c18031000004 m91 m90 6 0 := by unfold check; decide +kernel
theorem proof98 : check 0x31ef405c7d1f60c0a43787ed961519a000003 m91 m90 7 0 := by unfold check; decide +kernel
#print axioms proof90
#print axioms proof91
#print axioms proof92
#print axioms proof93
#print axioms proof94
#print axioms proof95
#print axioms proof96
#print axioms proof97
#print axioms proof98
end Cubic
