from paths import *
def pp(p):return '.e' if p=='e' else '.p'+p
def ff(f):return '('+','.join(map(pp,f))+')'
def dl(f):
    m=maximum(*f)
    return 4 if m in ('A271486','A271487') else 5 if m.startswith('A') else 0
print("""import Policy
set_option autoImplicit false
set_option maxHeartbeats 10000000
set_option maxRecDepth 8000
namespace Trip.Paths
def deadline : Rule → Nat""")
for f in pairs:
    if dl(f):print(' |',ff(f),'=>',dl(f))
print(""" | _ => 0
def through (f : Rule) (n : Nat) := ∃ s, ∀ i, i ≤ n → win f s i
def alive (f : Rule) : Nat → List V
 | 0 => [root]
 | n+1 => ((alive f n).flatMap fun x => [step f false x, step f true x]).filter
     (fun x => peak x == M f (n+1))
theorem aliveMem {f : Rule} {s : Ray} {n : Nat} (h : ∀ i, i ≤ n → win f s i) :
    point f s n ∈ alive f n := by
  induction n with
  | zero => exact List.mem_singleton.mpr rfl
  | succ n ih =>
    apply List.mem_filter.mpr
    refine ⟨List.mem_flatMap.mpr ⟨_,ih (fun i l => h i (by omega)),?_⟩,
      beq_iff_eq.mpr (h _ (Nat.le_refl _))⟩
    rw [next]
    cases s n <;> simp
theorem finiteCase (f : Rule) (s : Ray)
    (ok : (List.range (deadline f)).all (fun n => peak (point f s n) == M f n) = true)
    (no : alive f (deadline f) = []) (n : Nat) : through f n ↔ n < deadline f := by
  constructor
  · rintro ⟨r,h⟩
    apply Classical.byContradiction
    intro g
    have e := aliveMem (n:=deadline f) (s:=r) (f:=f) (fun i l => h i (by omega))
    rw [no] at e
    contradiction
  · intro hn
    exact ⟨s,fun i l => beq_iff_eq.mp (List.all_eq_true.mp ok i (List.mem_range.mpr (by omega)))⟩
""")
names=[]
for j,f in enumerate(pairs):
    F=ff(f);d=dl(f)
    if d:
        vs=list(front(f,d))
        for w in product(range(2),repeat=d-1):
            x=(1,1,1)
            for i,b in enumerate(w):
                x=child(f,x,b)
                if max(x)!=max(map(max,vs[i+1])):break
            else:break
        else:raise ValueError(f)
        s='fun n => decide (n ∈ '+str([k for k,b in enumerate(w) if b])+')'
        print(f'theorem fin{j} (n : Nat) : through {F} n ↔ n < deadline {F} := by')
        print(f'  apply finiteCase _ ({s}) <;> decide +kernel')
        continue
    print(f'theorem pos{j} : forever {F} := by')
    if maximum(*f)=='Fibonacci':
        print('  exact', 'alwaysL _' if f[0]=='12' else 'alwaysR _' if f[1]=='13' else 'alternate')
        continue
    vs=list(front(f,10))
    for w in [(0,0),(1,1),(0,1)]:
        x=(1,1,1);idx=[]
        for i,V in enumerate(vs):
            if max(x)!=max(map(max,V)):break
            if i>=8:idx.append(V.index(x))
            x=child(f,x,w[i%2])
        else:break
    else:raise ValueError(f)
    L=[tuple(zip(*v)) for v in zip(*vs[8:])]
    m=tuple(max(map(max,V)) for V in vs[8:])
    print('  apply cycleCert _', '.pad' if maximum(*f)=='Padovan' else '.nar',*['true' if x else 'false' for x in w])
    print('    ',L)
    print('    ',L[idx[0]],L[idx[1]],m,'<;> decide +kernel')
print("""
theorem classification (f : Rule) :
    (forever f ↔ deadline f = 0) ∧ (∀ n, through f n ↔ deadline f = 0 ∨ n < deadline f) := by
  have P (g : Rule) (a : deadline g = 0) (b : forever g) :
      (forever g ↔ deadline g = 0) ∧ (∀ n, through g n ↔ deadline g = 0 ∨ n < deadline g) :=
    ⟨iff_of_true b a,fun _ => iff_of_true (by obtain ⟨s,h⟩ := b; exact ⟨s,fun i _ => h i⟩) (.inl a)⟩
  have N (g : Rule) (a : deadline g ≠ 0) (b : ∀ n, through g n ↔ n < deadline g) :
      (forever g ↔ deadline g = 0) ∧ (∀ n, through g n ↔ deadline g = 0 ∨ n < deadline g) := by
    refine ⟨iff_of_false ?_ a, fun n => by simp [a,b n]⟩
    rintro ⟨s,h⟩
    exact Nat.lt_irrefl _ ((b _).mp ⟨s,fun i _ => h i⟩)
  rcases f with ⟨p,q⟩
  cases p <;> cases q""")
for f in product(perms,repeat=2):
    j=list(pairs).index(f)
    print(f'  · exact N {ff(f)} (by decide) fin{j}' if dl(f) else f'  · exact P {ff(f)} rfl pos{j}')
print("""
def optimal (t : Triple) (s : Ray) (n : Nat) :=
  ∀ w : List Bool, w.length = n → peak (walk (actual t) w) ≤ peak (walk (actual t) (addr s n))
theorem optimal_iff (t : Triple) (s : Ray) (n : Nat) : optimal t s n ↔ win (norm t) s n := by
  have eq (w : List Bool) : peak (walk (actual t) w) = peak (walk (step (norm t)) w) := by
    rw [← normal t,peak_turn]
  simp only [optimal,eq,← M_le,win,point]
  exact ⟨fun h => Nat.le_antisymm ((max_iff _ _).mp (Nat.le_refl _) _
    (allRows_spec.mpr (here _ _ _))) h, fun h => Nat.le_of_eq h.symm⟩
theorem question11 (t : Triple) :
    (∃ s, ∀ n, optimal t s n) ↔ deadline (norm t) = 0 := by
  simp only [optimal_iff]; exact (classification _).1
theorem sharp (t : Triple) (n : Nat) :
    (∃ s, ∀ i, i ≤ n → optimal t s i) ↔ deadline (norm t) = 0 ∨ n < deadline (norm t) := by
  simp only [optimal_iff]; exact (classification _).2 n
def rules := perms.flatMap fun a => perms.map fun b => (a,b)
def triples := perms.flatMap fun a => rules.map fun r => (a,r)
theorem coverage : triples.length = 216 ∧ triples.Nodup := by decide +kernel
theorem exhaustive (t : Triple) : t ∈ triples := by
  rcases t with ⟨a,b,c⟩
  exact List.mem_flatMap.mpr ⟨a,by cases a <;> decide,
    List.mem_map.mpr ⟨(b,c),by cases b <;> cases c <;> decide +kernel,rfl⟩⟩
theorem histogram : ([0,4,5].map fun k =>
    (triples.filter fun t => deadline (norm t) == k).length) = [156,24,36] := by decide +kernel
#print axioms question11
#print axioms sharp
#print axioms histogram
end Trip.Paths""")
