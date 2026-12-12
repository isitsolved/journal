lake env lean -o PowerResidues.olean PowerResidues.lean
lake env sh -c 'LEAN_PATH=".:$LEAN_PATH" lean Question12.lean'
