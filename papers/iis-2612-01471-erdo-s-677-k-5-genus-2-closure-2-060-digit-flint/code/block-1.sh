# 1. Verify SHA-256 checksums of all release files
sha256sum -c SHA256SUMS

# 2. Standalone H_3 MWS live closure (48/48 good primes audited + 45/48/53-prime live sieves -> 0)
python3 verifiers/ab1_mws_fixed/verify_h3_mws_standalone.py

# 3. Repaired H_12 MWS filter & removable-singularity audit (151/151 good primes + p=11,13 -> 0 mismatches)
python3 verifiers/ab1_mws_fixed/verify_h12_mws_standalone.py --verify-filters

# 4. H_4 and H_6 MWS affine audit (298/298 good primes p <= 2000 -> 0 mismatches)
python3 verifiers/ab1_mws_fixed/verify_h4_h6_mws_audit.py

# 5. End(J) = Z and P_lim not in J(Q) otimes Q certificates for all 7 curves
python3 verifiers/ab2_gaudron_rank4/ab2_certify_endz_and_plim.py

# 6. H_2 and H_{4/3} final AJ-hit height-ellipsoid rejection + small-v verification
python3 verifiers/ab5_h2_h43_closure/ab5_step3b_verify_hits_and_smallv.py

# 7. Exact small-v exclusion up to n <= 1,000,000 for H_{3/2}, H_4, H_6, H_{12}
python3 verifiers/w8_smallv_million/generate_and_verify_smallv_million_v152.py
