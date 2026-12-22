# Equation Registry

Auto-generated from `equation_registry.json` — do not edit manually.

**Last scan:** 2026-12-22T06:19:03.293260+00:00

## Summary

| Metric | Count |
|--------|------:|
| Total equations | 104 |
| Verified | 92 |
| Unverified | 0 |
| Stale | 12 |
| Critical impact | 11 |
| High impact | 34 |
| Medium impact | 38 |
| Low impact | 21 |

## skills/emc/scripts/emc_formulas.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-001 | `dm_radiation_v_m` | E = K × f² × A × I / r (differential-mode loop radiation) | emc_radiation | critical | **verified** |
| EQ-002 | `dm_radiation_dbuv_m` | dBµV/m = 20 × log₁₀(E × 10⁶) | unknown | medium | **verified** |
| EQ-003 | `cm_radiation_v_m` | E = 1.257e-6 × f × L × I_CM / r (common-mode cable radiation) | emc_radiation | critical | **verified** |
| EQ-004 | `trapezoidal_harmonic_amplitude` | A_n = \|a₀ × sinc(nπτ/T) × sinc(nπt_r/T)\| (trapezoidal harmonic) | emc_radiation | critical | **verified** |
| EQ-005 | `trapezoidal_corner_frequencies` | f₁ = 1/(πτ), f₂ = 1/(πt_r) (trapezoidal envelope corners) | emc_radiation | critical | **verified** |
| EQ-006 | `cavity_resonance_hz` | f_mn = (c/2√εr) × √((m/L)² + (n/W)²) (PCB cavity resonance) | emc_radiation | critical | **verified** |
| EQ-007 | `bandwidth_from_rise_time` | BW = 0.35/t_r (3dB bandwidth from 10-90% rise time) | signal_integrity | medium | **verified** |
| EQ-008 | `knee_frequency` | f_knee = 0.5/t_r (EMC spectral content upper bound) | emc_radiation | critical | **verified** |
| EQ-009 | `wavelength_in_pcb` | λ = c/(f × √εr) (wavelength in PCB dielectric) | signal_integrity | medium | **verified** |
| EQ-010 | `via_inductance_nh` | L = 0.2h(ln(4h/d)+1) nH (via self-inductance) | parasitic | high | **verified** |
| EQ-011 | `interplane_capacitance_pf_per_cm2` | C = ε₀εr/d (interplane capacitance per unit area) | parasitic | high | **verified** |
| EQ-012 | `cap_self_resonant_freq` | f_SRF = 1/(2π√(LC)) (capacitor self-resonant frequency) | emc_radiation | critical | **verified** |
| EQ-025 | `cm_max_current_a` | I_max = E_limit × r / (µ₀ × f × L) (max CM current) | unknown | medium | **verified** |
| EQ-026 | `cm_radiation_dbuv_m` | dBµV/m = 20 × log₁₀(E × 10⁶) (CM radiation in dBuV/m) | emc_radiation | critical | **verified** |
| EQ-027 | `dm_max_loop_area_m2` | A = E_limit × r / (K × f² × I) (max allowable loop area) | unknown | medium | **verified** |
| EQ-028 | `harmonic_spectrum` | Full harmonic spectrum using EQ-004 per harmonic | emc_radiation | critical | **verified** |
| EQ-029 | `parallel_cap_impedance` | 1/Z_total = Σ(1/Z_i) (parallel impedance combination) | impedance | high | **verified** |
| EQ-030 | `pdn_impedance_sweep` | Z(f) = parallel cap impedance swept over log frequency | impedance | high | **verified** |
| EQ-031 | `point_to_segment_distance` | d = perpendicular distance from point to line segment | unknown | medium | **verified** |
| EQ-032 | `propagation_delay_ps_per_mm` | delay = √((εr+1)/2)/c (microstrip propagation delay) | signal_integrity | medium | **verified** |
| EQ-033 | `trace_inductance_nh_per_mm` | L/mm = Z₀/v_phase (Wheeler microstrip inductance per mm) | parasitic | high | **verified** |
| EQ-089 | `cap_value_for_srf` | C = 1 / (4π² × f_SRF² × ESL) (inverse SRF for cap selection) | impedance | high | **verified** |
| EQ-090 | `round_to_e12` | E12 decade normalization via log10 (standard component value selection) | parasitic | high | **verified** |
| EQ-091 | `trace_inductance_h` | L = Z₀/v_phase × length (Wheeler microstrip inductance) | parasitic | high | **verified** |
| EQ-092 | `distributed_pdn_impedance_sweep` | Z_IC = Z_local \|\| (Z_reg + Z_trace) (distributed PDN impedance) | impedance | high | **verified** |
| EQ-105 | `estimate_inductor_h_field` | H = (m · sin θ) / (4π · r³), with m = N · I · A (magnetic moment) | unknown | medium | **verified** |
| EQ-108 | `None` | R_trace = rho * L / (W * T) — DC trace resistance | emc_radiation | critical | **stale** |

## skills/emc/scripts/emc_rules.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-034 | `check_connector_area_stitching` | Via density in connector proximity region | parasitic | high | **verified** |
| EQ-035 | `check_connector_filtering` | d = √(Δx²+Δy²) (filter-to-connector distance) | filter_design | high | **verified** |
| EQ-036 | `check_diff_pair_cm_radiation` | E_cm from V_cm and cable length using EQ-003 | unknown | medium | **verified** |
| EQ-037 | `check_emi_filter_effectiveness` | ratio = f_sw/f_cutoff; ratio >= 5 for adequate EMI filter | filter_design | high | **verified** |
| EQ-038 | `check_esd_protection_path` | V_overshoot = L × dI/dt; dI/dt = 37.5 GA/s for 8kV ESD | unknown | medium | **verified** |
| EQ-039 | `check_ground_pour_ring` | Edge coverage from GND zone bounding box sampling | unknown | medium | **verified** |
| EQ-040 | `check_layer_transition_stitching` | Via distance from layer transition vias | parasitic | high | **verified** |
| EQ-041 | `check_pdn_impedance` | Z_pdn(f) vs Z_target = V×ripple%/(0.5×I_transient) | unknown | medium | **verified** |
| EQ-042 | `check_thermal_emc` | DC bias derating lookup + ferrite µ thermal degradation | thermal | medium | **verified** |
| EQ-043 | `check_via_stitching` | spacing = √(area/count) vs λ/20 (via stitching check) | parasitic | high | **verified** |
| EQ-086 | `check_decoupling_via_distance` | d = √(Δx²+Δy²) (cap-to-via distance for connection inductance) | parasitic | high | **verified** |
| EQ-087 | `check_clock_near_connector` | d = √(Δx²+Δy²) (clock trace midpoint to connector distance) | parasitic | high | **verified** |
| EQ-088 | `check_input_cap_loop_area` | A = polygon_area(cap, IC, inductor) (hot loop area estimation) | unknown | medium | **verified** |
| EQ-093 | `_suggest_pdn_cap` | C_suggest = 1/(4π²f²ESL) then round to E12 (PDN cap selection) | impedance | medium | **verified** |
| EQ-094 | `estimate_switching_emissions` | V_n = V_peak × 2/(nπ) × sin(nπD) (trapezoidal harmonic envelope) | emc_radiation | critical | **verified** |
| EQ-095 | `check_switching_node_area` | A_track = Σ(width_mm × length_mm) (switching node copper area) | emc_radiation | medium | **verified** |
| EQ-096 | `check_pdn_distributed` | I_reflected = P_downstream / V_upstream (reflected transient current) | impedance | medium | **verified** |
| EQ-106 | `check_inductor_leakage` | Proximity gate — emit ML-001 when d_mm <= 15mm. | unknown | medium | **stale** |

## skills/kicad/scripts/kicad_core/passives.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-067 | `estimate_cap_esr` | ESR estimate from package size + capacitance (empirical) | unknown | medium | **verified** |

## skills/kicad/scripts/kicad_core/pdn.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-013 | `cap_branch_z` | Z = ESR + j(ωL - 1/ωC) (series RLC impedance) | impedance | high | **verified** |

## skills/kicad/scripts/kicad_core/values.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-068 | `_parse_value` | SI prefix: p=1e-12 n=1e-9 u=1e-6 m=1e-3 k=1e3 M=1e6 | unknown | medium | **verified** |
| EQ-107 | `snap_to_e_series` | Log-decade snapping — normalize v into [1, 10) via | unknown | medium | **stale** |

## skills/kicad/scripts/pcb/assembly.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-048 | `analyze_decoupling_placement` | d = √(Δx²+Δy²) (cap-to-IC distance) | geometry | low | **verified** |
| EQ-056 | `analyze_tombstoning_risk` | d = √(Δx²+Δy²) (pad center asymmetry) | geometry | low | **verified** |
| EQ-101 | `_min_power_pad_distance` | d = √((x1-x2)² + (y1-y2)²) over all pad pairs; return minimum. | geometry | low | **verified** |

## skills/kicad/scripts/pcb/copper.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-054 | `analyze_thermal_pad_vias` | effective = Σ(drill/0.3)² (drill-weighted via count) | thermal | medium | **verified** |
| EQ-055 | `analyze_thermal_vias` | density = count / area_cm² (thermal via density) | thermal | medium | **verified** |
| EQ-058 | `analyze_vias` | area = π(d/2)² (via annular ring) | geometry | low | **verified** |
| EQ-102 | `_nearest_zone_copper_distance` | d = √((px-zx)² + (py-zy)²) for point-to-zone-pour proximity. | geometry | low | **verified** |
| EQ-103 | `analyze_board_edge_via_clearance` | d = min distance from the via centre to any Edge.Cuts edge (lines, rects, | geometry | low | **stale** |

## skills/kicad/scripts/pcb/dfm.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-049 | `analyze_dfm` | d = √(Δx²+Δy²) (DFM clearance measurement) | geometry | low | **verified** |

## skills/kicad/scripts/pcb/geometry.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-044 | `_arc_length_3pt` | arc = R × θ from circumcircle (3-point arc length) | geometry | low | **verified** |
| EQ-047 | `_norm` | Angle normalization to [0, 2π) | geometry | low | **verified** |
| EQ-098 | `_dist_point_to_segment` | d = min(\|\|P - (A + t(B-A))\|\|) with t clamped to [0,1] | geometry | low | **verified** |
| EQ-099 | `None` | Perimeter sample at (x + r·cos(iπ/4), y + r·sin(iπ/4)) for i=0..7 | geometry | low | **stale** |

## skills/kicad/scripts/pcb/presentation.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-059 | `compute_statistics` | d = √(w²+h²) (board diagonal) | geometry | low | **verified** |

## skills/kicad/scripts/pcb/reader.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-060 | `extract_footprints` | x'=x·cosθ-y·sinθ, y'=x·sinθ+y·cosθ (2D rotation) | geometry | low | **verified** |
| EQ-100 | `extract_board_outline` | Arc bounding box — 3-point circumscribed circle via | geometry | low | **verified** |

## skills/kicad/scripts/pcb/routing.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-023 | `_microstrip_impedance` | Z₀ = (60/√εeff)ln(8h/w+w/4h) (Hammerstad narrow microstrip) | impedance | high | **verified** |
| EQ-024 | `_microstrip_impedance` | Z₀ = 120π/(√εeff(w/h+1.393+0.667ln(w/h+1.444))) (Hammerstad wide) | impedance | high | **verified** |
| EQ-045 | `_build_routing_graph` | d = √(Δx²+Δy²) (routing graph edge weight) | geometry | low | **verified** |
| EQ-046 | `_mark` | d = √(Δx²+Δy²) (grid cell marking) | geometry | low | **verified** |
| EQ-050 | `analyze_net_lengths` | L = √(Δx²+Δy²) (track segment length) | geometry | low | **verified** |
| EQ-051 | `analyze_pad_to_pad_distances` | d = √(Δx²+Δy²) (pad-to-pad distance) | geometry | low | **verified** |
| EQ-052 | `analyze_power_nets` | d = √(Δx²+Δy²) (Euclidean distance) | geometry | low | **verified** |
| EQ-053 | `analyze_return_path_continuity` | d = √(Δx²+Δy²) (trace-to-plane gap detection) | geometry | low | **verified** |
| EQ-057 | `analyze_trace_proximity` | d = √(Δx²+Δy²) (grid-based proximity scan) | geometry | low | **verified** |
| EQ-109 | `_microstrip_impedance` | εeff = (εr+1)/2 + (εr−1)/2·[(1+12h/w)^−½ + 0.04(1−w/h)² for w/h<1] (Hammerstad) | unknown | medium | **verified** |

## skills/kicad/scripts/schematic/audits.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-064 | `analyze_wire_geometry` | L = √(Δx²+Δy²) (wire segment length) | filter_design | high | **verified** |

## skills/kicad/scripts/schematic/net_analysis.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-097 | `_detect_i2c_buses` | t_r = 0.8473 * R_pullup * C_bus (RC time constant to 70% VDD) | filter_design | high | **verified** |

## skills/kicad/scripts/schematic/system_analyses.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-061 | `analyze_pdn_impedance` | Z = ESR + j(2πfL - 1/(2πfC)) per cap, branches in parallel | filter_design | high | **verified** |
| EQ-062 | `analyze_pdn_impedance` | \|Z\| = √(ESR²+(ωL-1/ωC)²) swept over frequency | impedance | high | **verified** |
| EQ-063 | `analyze_protocol_compliance` | t_rise = 0.8473 × R × C (I2C rise time estimation) | filter_design | high | **verified** |

## skills/kicad/scripts/signal_detectors.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-020 | `detect_rc_filters` | f_c = 1/(2πRC) (RC filter cutoff frequency) | filter_design | high | **verified** |
| EQ-021 | `detect_lc_filters` | f₀ = 1/(2π√(LC)) (LC resonant frequency) | filter_design | high | **verified** |
| EQ-022 | `detect_lc_filters` | Z₀ = √(L/C) (LC characteristic impedance) | filter_design | high | **verified** |
| EQ-069 | `detect_decoupling` | f_SRF = 1/(2π√(ESL×C)) (decoupling SRF) | filter_design | high | **verified** |
| EQ-070 | `detect_design_observations` | Threshold comparisons for design quality metrics | filter_design | high | **verified** |
| EQ-071 | `detect_opamp_circuits` | G = 1+Rf/Ri or -Rf/Ri; G_dB = 20log₁₀\|G\| (opamp gain) | opamp | medium | **verified** |

## skills/spice/scripts/extract_parasitics.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-016 | `trace_resistance` | R = ρL/(WT) (DC trace resistance) | parasitic | high | **verified** |
| EQ-017 | `via_resistance` | R = ρH/(π(r²outer-r²inner)) (via barrel resistance) | parasitic | high | **verified** |
| EQ-018 | `via_inductance` | L = (µ₀H/2π)ln(2H/D) (via self-inductance) | parasitic | high | **verified** |
| EQ-019 | `coupling_capacitance` | C = ε₀εrLT/S (inter-trace coupling capacitance, parallel-plate approx) | parasitic | high | **verified** |
| EQ-072 | `extract_parasitics` | Orchestrates EQ-016..019 per net from PCB data | parasitic | high | **verified** |

## skills/spice/scripts/spice_model_generator.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-073 | `generate_comparator_model` | V_out = Aol × (V+ - V-) clamped (comparator model) | spice_model | medium | **stale** |
| EQ-074 | `generate_opamp_model` | GBW = Aol × f_pole (opamp behavioral SPICE model) | spice_model | medium | **stale** |

## skills/spice/scripts/spice_models.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-075 | `_format_eng` | SI engineering notation formatting | spice_model | medium | **verified** |

## skills/spice/scripts/spice_results.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-076 | `evaluate_bridge_circuit` | Gate sweep Vgs threshold detection | spice_model | medium | **verified** |
| EQ-077 | `evaluate_snubber` | f_damp from AC impedance minimum detection | spice_model | medium | **verified** |
| EQ-078 | `evaluate_transistor_circuit` | Vth from DC sweep (transistor threshold detection) | spice_model | medium | **verified** |

## skills/spice/scripts/spice_templates.py

| ID | Function | Formula | Category | Impact | Status |
|---|---|---|---|---|---|
| EQ-079 | `_get_parasitic_lines` | R_trace + L_via parasitic element injection | spice_model | medium | **verified** |
| EQ-080 | `generate_crystal_circuit` | C_L = 1/(1/C₁+1/C₂) + C_stray (crystal load cap) | spice_model | medium | **stale** |
| EQ-081 | `generate_decoupling` | \|Z\| at target freq from ESR+ESL cap model | spice_model | medium | **stale** |
| EQ-082 | `generate_inrush` | I_peak = V/R at t=0 (startup inrush current) | spice_model | medium | **stale** |
| EQ-083 | `generate_lc_filter` | f₀ = 1/(2π√(LC)) testbench (validates EQ-021) | spice_model | medium | **stale** |
| EQ-084 | `generate_opamp_circuit` | G_expected = 1+Rf/Ri or -Rf/Ri (validates EQ-071) | spice_model | medium | **verified** |
| EQ-085 | `generate_snubber` | f_damp = 1/(2πRC) (snubber damping frequency) | spice_model | medium | **stale** |
