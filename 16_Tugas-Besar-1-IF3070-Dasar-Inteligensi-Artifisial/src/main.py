import json
import os
from models import Barang
import algorithms
import pandas as pd
import time

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "input.json")
    
    with open(input_file) as f:
        data = json.load(f)

    kapasitas = data["kapasitas_kontainer"]
    data_barang = data["barang"]
    barang_list = [Barang(b["id"], b["ukuran"]) for b in data_barang]

    print("="*80)
    print("BIN PACKING PROBLEM - ALGORITMA OPTIMASI")
    print("="*80)
    print(f"\nJumlah Barang: {len(barang_list)}")
    print(f"Kapasitas Kontainer: {kapasitas}\n")

    # Buat 1 random initial state
    initial_state = algorithms.random_initial_state(barang_list, kapasitas)
    
    print("=== INITIAL STATE (RANDOM - UNTUK HC & SA) ===")
    print(initial_state)
    print(f"Objektif Awal: {initial_state.objective():.2f}")
    print(f"Kontainer Awal: {len(initial_state.containers)}")
    print("="*80)

    # ========== ALGORITMA 1: STEEPEST ASCENT HILL CLIMBING ==========
    print("\n" + "="*80)
    print("ALGORITMA 1: STEEPEST ASCENT HILL CLIMBING")
    print("="*80 + "\n")
    
    start_time = time.time()
    final_state_hc, iterations_hc, history_hc = algorithms.hc_steepest_ascent(
        initial_state.copy(),
        kapasitas, 
        max_iterations=1000
    )
    duration_hc = time.time() - start_time
    
    print("\n--- Ringkasan Steepest Ascent ---")
    print(f"Objektif Awal    : {initial_state.objective():.2f}")
    print(f"Objektif Akhir   : {final_state_hc.objective():.2f}")
    print(f"Peningkatan      : {final_state_hc.objective() - initial_state.objective():.2f}")
    print(f"Kontainer Awal   : {len(initial_state.containers)}")
    print(f"Kontainer Akhir  : {len(final_state_hc.containers)}")
    print(f"Total Iterasi    : {iterations_hc}")
    print(f"Durasi           : {duration_hc:.2f} detik")
    
    if len(initial_state.containers) > len(final_state_hc.containers):
        saved = len(initial_state.containers) - len(final_state_hc.containers)
        print(f"Penghematan      : {saved} kontainer")

    df_steepest = pd.DataFrame(history_hc, columns=["ObjectiveValue"])
    df_steepest.index = range(1, len(df_steepest) + 1)
    df_steepest.index.name = "Iteration"
    df_steepest.to_csv("steepest_history.csv")

    # ========== ALGORITMA 2: STOCHASTIC HILL CLIMBING ==========
    print("\n" + "="*80)
    print("ALGORITMA 2: STOCHASTIC HILL CLIMBING")
    print("="*80 + "\n")
    
    start_time = time.time()
    final_state_stochastic, iterations_stochastic, history_stochastic = algorithms.hc_stochastic(
        initial_state.copy(),
        kapasitas,
        max_iterations=1000
    )
    duration_stochastic = time.time() - start_time
    
    print("\n--- Ringkasan Stochastic HC ---")
    print(f"Objektif Awal    : {initial_state.objective():.2f}")
    print(f"Objektif Akhir   : {final_state_stochastic.objective():.2f}")
    print(f"Peningkatan      : {final_state_stochastic.objective() - initial_state.objective():.2f}")
    print(f"Kontainer Awal   : {len(initial_state.containers)}")
    print(f"Kontainer Akhir  : {len(final_state_stochastic.containers)}")
    print(f"Total Iterasi    : {iterations_stochastic}")
    print(f"Durasi           : {duration_stochastic:.2f} detik")
    
    if len(initial_state.containers) > len(final_state_stochastic.containers):
        saved = len(initial_state.containers) - len(final_state_stochastic.containers)
        print(f"Penghematan      : {saved} kontainer")

    df_stochastic = pd.DataFrame(history_stochastic, columns=["ObjectiveValue"])
    df_stochastic.index = range(1, len(df_stochastic) + 1)
    df_stochastic.index.name = "Iteration"
    df_stochastic.to_csv("stochastic_history.csv")

    # ========== ALGORITMA 3: HILL CLIMBING WITH SIDEWAYS MOVE ==========
    print("\n" + "="*80)
    print("ALGORITMA 3: HILL CLIMBING WITH SIDEWAYS MOVE")
    print("="*80 + "\n")
    
    start_time = time.time()
    final_state_sideways, iterations_sideways, history_sideways = algorithms.hc_sideways_move(
        initial_state.copy(),
        kapasitas,
        max_iterations=1000,
        max_sideways=100
    )
    duration_sideways = time.time() - start_time
    
    print("\n--- Ringkasan HC with Sideways Move ---")
    print(f"Objektif Awal    : {initial_state.objective():.2f}")
    print(f"Objektif Akhir   : {final_state_sideways.objective():.2f}")
    print(f"Peningkatan      : {final_state_sideways.objective() - initial_state.objective():.2f}")
    print(f"Kontainer Awal   : {len(initial_state.containers)}")
    print(f"Kontainer Akhir  : {len(final_state_sideways.containers)}")
    print(f"Total Iterasi    : {iterations_sideways}")
    print(f"Durasi           : {duration_sideways:.2f} detik")
    
    if len(initial_state.containers) > len(final_state_sideways.containers):
        saved = len(initial_state.containers) - len(final_state_sideways.containers)
        print(f"Penghematan      : {saved} kontainer")

    df_sideways = pd.DataFrame(history_sideways, columns=["ObjectiveValue"])
    df_sideways.index = range(1, len(df_sideways) + 1)
    df_sideways.index.name = "Iteration"
    df_sideways.to_csv("sideways_history.csv")

    # ========== ALGORITMA 4: RANDOM RESTART HILL CLIMBING ==========
    print("\n" + "="*80)
    print("ALGORITMA 4: RANDOM RESTART HILL CLIMBING")
    print("="*80 + "\n")
    
    start_time = time.time()
    final_state_rr, total_iter_rr, history_rr, restarts_rr = algorithms.hc_random_restart(
        barang_list,
        kapasitas,
        num_restarts=10,
        max_iterations=1000
    )
    duration_rr = time.time() - start_time
    
    print("\n--- Ringkasan Random Restart HC ---")
    print(f"Objektif Terbaik : {final_state_rr.objective():.2f}")
    print(f"Kontainer Akhir  : {len(final_state_rr.containers)}")
    print(f"Total Iterasi    : {total_iter_rr} (semua restart)")
    print(f"Jumlah Restart   : 10")
    print(f"Durasi           : {duration_rr:.2f} detik")
    
    df_restarts = pd.DataFrame(restarts_rr)
    df_restarts.to_csv("random_restart_summary.csv", index=False)
    
    df_rr = pd.DataFrame(history_rr, columns=["ObjectiveValue"])
    df_rr.index = range(1, len(df_rr) + 1)
    df_rr.index.name = "Iteration"
    df_rr.to_csv("random_restart_history.csv")

   # ========== ALGORITMA 5: SIMULATED ANNEALING ==========
    print("\n" + "="*80)
    print("ALGORITMA 5: SIMULATED ANNEALING")
    print("="*80 + "\n")

    print("Simulated Annealing")
    print("Running algorithm... (this may take a while)")
    
    start_time = time.time()
    final_state_sa, iterations_sa,plot_p, freq_stuck, history_sa = algorithms.simulated_annealing(
        initial_state.copy(),
        kapasitas
    )
    duration_sa = time.time() - start_time

    print("FINAL STATE (Simulated Annealing)")
    print(final_state_sa)
    print(f"\nFinal Objective Value: {final_state_sa.objective():.4f}")
    print(f"Containers Used: {len(final_state_sa.containers)}")
    print(f"Total Iterations: {iterations_sa}")

    print("\n--- Ringkasan Simulated Annealing ---")
    print(f"Objektif Awal    : {initial_state.objective():.2f}")
    print(f"Objektif Akhir   : {final_state_sa.objective():.2f}")
    print(f"Peningkatan      : {final_state_sa.objective() - initial_state.objective():.2f}")
    print(f"Kontainer Awal   : {len(initial_state.containers)}")
    print(f"Kontainer Akhir  : {len(final_state_sa.containers)}")
    print(f"Total Iterasi    : {iterations_sa}")
    print(f"Total Stuck      : {freq_stuck}")
    print(f"Durasi           : {duration_sa:.2f} detik")

    if len(initial_state.containers) > len(final_state_sa.containers):
        saved_sa = len(initial_state.containers) - len(final_state_sa.containers)
        print(f"Penghematan      : {saved_sa} kontainer")

    # Save history
    df_annealing = pd.DataFrame(history_sa, columns=["ObjectiveValue"])
    df_annealing.index = range(1, len(df_annealing) + 1)
    df_annealing.index.name = "Iteration"
    df_annealing["Probability"] = plot_p
    df_annealing.to_csv("annealing_history.csv")
    
    # ========== ALGORITMA 6: GENETIC ALGORITHM - 36 RUNS ==========
    print("\n" + "="*80)
    print("ALGORITMA 6: GENETIC ALGORITHM - EKSPERIMEN LENGKAP (36 RUNS)")
    print("="*80 + "\n")
    
    ga_results = []
    run_counter = 0
    
    # variasi parameter
    mutation_rates = [0.1, 0.2]
    gen_variations = [50, 100, 200]
    pop_variations = [30, 50, 100]

    for mr_idx, mutation_rate in enumerate(mutation_rates, start=1):
        print("\n" + "="*80)
        print(f"MUTATION RATE {mr_idx} = {mutation_rate}")
        print("="*80)
        
        # ===== EKSPERIMEN 1: Populasi KONSTAN = 30, Variasi Generasi =====
        print("\n" + "="*60)
        print(f"EKSPERIMEN 1 (MR{mr_idx}): CONTROL POPULATION = 30, VARY GENERATIONS")
        print("="*60)
        
        for gen_idx, gen in enumerate(gen_variations, start=1):
            for run in range(1, 4):  # 3 runs
                run_counter += 1
                
                exp_name = f"MR{mr_idx}_ControlPop_Gen{gen_idx}_Run{run}"
                
                print(f"\n--- RUN {run_counter}/36: {exp_name} (Pop=30, Gen={gen}, Mut={mutation_rate}) ---")
                
                start_time = time.time()
                final_ga, total_gen, max_hist, avg_hist = algorithms.genetic_algorithm(
                    barang_list, 
                    kapasitas,
                    population_size=30,
                    generations=gen,
                    mutation_rate=mutation_rate
                )
                duration = time.time() - start_time
                
                ga_results.append({
                    'RunID': run_counter,
                    'ExperimentName': exp_name,
                    'ExperimentType': 'ControlPop_VaryGen',
                    'MutationRate': mutation_rate,
                    'MutationRateIndex': mr_idx,
                    'Population': 30,
                    'Generations': gen,
                    'GenerationIndex': gen_idx,
                    'Repetition': run,
                    'FinalObjective': final_ga.objective(),
                    'FinalContainers': len(final_ga.containers),
                    'Duration': duration
                })
                
                # Save individual history
                df_ga = pd.DataFrame({
                    'MaxFitness': max_hist,
                    'AvgFitness': avg_hist
                })
                df_ga.index = range(1, len(df_ga) + 1)
                df_ga.index.name = "Generation"
                df_ga.to_csv(f"ga_{exp_name}.csv")
        
        # ===== EKSPERIMEN 2: Generasi KONSTAN = 100, Variasi Populasi =====
        print("\n" + "="*60)
        print(f"EKSPERIMEN 2 (MR{mr_idx}): CONTROL GENERATIONS = 100, VARY POPULATION")
        print("="*60)
        
        for pop_idx, pop in enumerate(pop_variations, start=1):
            for run in range(1, 4):  # 3 runs
                run_counter += 1
                
                exp_name = f"MR{mr_idx}_ControlGen_Pop{pop_idx}_Run{run}"
                
                print(f"\n--- RUN {run_counter}/36: {exp_name} (Pop={pop}, Gen=100, Mut={mutation_rate}) ---")
                
                start_time = time.time()
                final_ga, total_gen, max_hist, avg_hist = algorithms.genetic_algorithm(
                    barang_list, 
                    kapasitas,
                    population_size=pop,
                    generations=100,
                    mutation_rate=mutation_rate
                )
                duration = time.time() - start_time
                
                ga_results.append({
                    'RunID': run_counter,
                    'ExperimentName': exp_name,
                    'ExperimentType': 'ControlGen_VaryPop',
                    'MutationRate': mutation_rate,
                    'MutationRateIndex': mr_idx,
                    'Population': pop,
                    'PopulationIndex': pop_idx,
                    'Generations': 100,
                    'Repetition': run,
                    'FinalObjective': final_ga.objective(),
                    'FinalContainers': len(final_ga.containers),
                    'Duration': duration
                })
                
                # Save individual history
                df_ga = pd.DataFrame({
                    'MaxFitness': max_hist,
                    'AvgFitness': avg_hist
                })
                df_ga.index = range(1, len(df_ga) + 1)
                df_ga.index.name = "Generation"
                df_ga.to_csv(f"ga_{exp_name}.csv")

    # ========== SUMMARY 36 RUNS ==========
    print("\n" + "="*80)
    print(f"RINGKASAN SEMUA {run_counter} RUNS GENETIC ALGORITHM")
    print("="*80)
    
    df_ga_summary = pd.DataFrame(ga_results)
    print(df_ga_summary[['RunID', 'ExperimentName', 'FinalObjective', 'FinalContainers', 'Duration']].to_string(index=False))
    df_ga_summary.to_csv("ga_all_36_runs_summary.csv", index=False)
    
    # ========== STATISTIK PER KONFIGURASI (RATA-RATA 3 RUNS) ==========
    print("\n" + "="*80)
    print("STATISTIK PER KONFIGURASI (RATA-RATA DARI 3 RUNS)")
    print("="*80)
    
    # Group by konfigurasi (tanpa Repetition)
    df_ga_summary['ConfigKey'] = (
        'MR' + df_ga_summary['MutationRateIndex'].astype(str) + '_' + 
        df_ga_summary['ExperimentType']
    )
    
    # Untuk Exp1 (Vary Gen): tambahkan Gen index
    mask_exp1 = df_ga_summary['ExperimentType'] == 'ControlPop_VaryGen'
    df_ga_summary.loc[mask_exp1, 'ConfigKey'] = (
        df_ga_summary.loc[mask_exp1, 'ConfigKey'] + 
        '_Gen' + df_ga_summary.loc[mask_exp1, 'GenerationIndex'].astype(str)
    )
    
    # Untuk Exp2 (Vary Pop): tambahkan Pop index
    mask_exp2 = df_ga_summary['ExperimentType'] == 'ControlGen_VaryPop'
    df_ga_summary.loc[mask_exp2, 'ConfigKey'] = (
        df_ga_summary.loc[mask_exp2, 'ConfigKey'] + 
        '_Pop' + df_ga_summary.loc[mask_exp2, 'PopulationIndex'].astype(str)
    )
    
    stats = df_ga_summary.groupby('ConfigKey').agg({
        'FinalObjective': ['mean', 'std', 'min', 'max'],
        'FinalContainers': ['mean', 'std', 'min', 'max'],
        'Duration': ['mean', 'std']
    }).round(2)
    
    print(stats)
    stats.to_csv("ga_config_statistics.csv")
    
    # ========== FIND BEST CONFIGURATION ==========
    avg_objectives = df_ga_summary.groupby('ConfigKey')['FinalObjective'].mean()
    best_config_key = avg_objectives.idxmax()
    best_config_avg_obj = avg_objectives.max()
    
    best_single_run = df_ga_summary.loc[df_ga_summary['FinalObjective'].idxmax()]
    
    print("\n" + "="*80)
    print("KONFIGURASI TERBAIK (BERDASARKAN RATA-RATA 3 RUNS):")
    print("="*80)
    print(f"Config              : {best_config_key}")
    print(f"Avg Final Objective : {best_config_avg_obj:.2f}")
    
    print("\n" + "="*80)
    print("SINGLE RUN TERBAIK (DARI SEMUA 36 RUNS):")
    print("="*80)
    print(f"RunID               : {best_single_run['RunID']}")
    print(f"Experiment Name     : {best_single_run['ExperimentName']}")
    print(f"Final Objective     : {best_single_run['FinalObjective']:.2f}")
    print(f"Final Containers    : {int(best_single_run['FinalContainers'])}")
    print(f"Duration            : {best_single_run['Duration']:.2f} detik")

    # ========== PERBANDINGAN AKHIR SEMUA ALGORITMA ==========
    print("\n" + "="*80)
    print("PERBANDINGAN HASIL SEMUA ALGORITMA")
    print("="*80)
    print(f"{'Algoritma':<50} | {'Objektif':<12} | {'Kontainer':<10} | {'Durasi (s)':<12}")
    print("-" * 95)
    print(f"{'1. Steepest Ascent HC':<50} | {final_state_hc.objective():<12.2f} | {len(final_state_hc.containers):<10} | {duration_hc:<12.2f}")
    print(f"{'2. Stochastic HC':<50} | {final_state_stochastic.objective():<12.2f} | {len(final_state_stochastic.containers):<10} | {duration_stochastic:<12.2f}")
    print(f"{'3. HC with Sideways Move':<50} | {final_state_sideways.objective():<12.2f} | {len(final_state_sideways.containers):<10} | {duration_sideways:<12.2f}")
    print(f"{'4. Random Restart HC':<50} | {final_state_rr.objective():<12.2f} | {len(final_state_rr.containers):<10} | {duration_rr:<12.2f}")
    print(f"{'5. Simulated Annealing':<50} | {final_state_sa.objective():<12.2f} | {len(final_state_sa.containers):<10} | {duration_sa:<12.2f}")
    print(f"{'6. GA Best Single Run':<50} | {best_single_run['FinalObjective']:<12.2f} | {int(best_single_run['FinalContainers']):<10} | {best_single_run['Duration']:<12.2f}")
    print("="*95)
    
    # Find overall winner
    all_results = [
        ("Steepest Ascent HC", final_state_hc.objective()),
        ("Stochastic HC", final_state_stochastic.objective()),
        ("HC with Sideways Move", final_state_sideways.objective()),
        ("Random Restart HC", final_state_rr.objective()),
        ("Simulated Annealing", final_state_sa.objective()),
        (f"GA ({best_single_run['ExperimentName']})", best_single_run['FinalObjective'])
    ]
    
    winner_name, winner_obj = max(all_results, key=lambda x: x[1])
    winner_experiment_name = best_single_run['ExperimentName'] if 'GA' in winner_name else None

    print("\n" + "="*80)
    print(f"   ALGORITMA TERBAIK: {winner_name}")
    print(f"   Objective: {winner_obj:.2f}")
    print("="*80)