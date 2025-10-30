import models
import random
import math
import pandas as pd

def random_initial_state(barang_list: list, container_capacity: int) -> models.State:
    """Buat initial state dengan assignment RANDOM"""
    containers = [models.Container(container_capacity)]
    
    for barang in barang_list:
        target_idx = random.randint(0, len(containers) - 1)
        
        if not containers[target_idx].can_add(barang):
            new_container = models.Container(container_capacity)
            new_container.add(barang)
            containers.append(new_container)
        else:
            containers[target_idx].add(barang)
    
    return models.State(containers)

def get_neighbors(state: models.State, container_capacity: int) -> list:
    neighbors = []
    
    for i, container in enumerate(state.containers):
        for j, barang in enumerate(container.barang):
            for k, target_container in enumerate(state.containers):
                if k != i:  
                    new_state = state.copy()
                    item = new_state.containers[i].barang.pop(j)
                    
                    if new_state.containers[k].can_add(item):
                        new_state.containers[k].add(item)
                        new_state.containers = [c for c in new_state.containers if len(c.barang) > 0]
                        neighbors.append(new_state)

            new_state = state.copy()
            item = new_state.containers[i].barang.pop(j)
            
            new_container = models.Container(container_capacity)
            new_container.add(item)
            new_state.containers.append(new_container)
            new_state.containers = [c for c in new_state.containers if len(c.barang) > 0]
            
            neighbors.append(new_state)    

    for i, container1 in enumerate(state.containers):
        for j, item1 in enumerate(container1.barang):
            for k, container2 in enumerate(state.containers):
                if k <= i: 
                    continue
                for l, item2 in enumerate(container2.barang):
                    new_state = state.copy()
                    
                    removed1 = new_state.containers[i].barang.pop(j)
                    removed2 = new_state.containers[k].barang.pop(l)
                    
                    if (new_state.containers[i].sisa + removed1.ukuran >= removed2.ukuran and
                        new_state.containers[k].sisa + removed2.ukuran >= removed1.ukuran):
                        
                        new_state.containers[i].barang.append(removed2)
                        new_state.containers[k].barang.append(removed1)
                        
                        new_state.containers = [c for c in new_state.containers if len(c.barang) > 0]
                        neighbors.append(new_state)
    return neighbors

def hc_steepest_ascent(initial: models.State, container_capacity: int, max_iterations: int = 1000) -> tuple:
    current_state = initial
    current_objective = current_state.objective()
    iteration = 0
    objective_history = [current_objective]
    
    print(f"Starting objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")

    while iteration < max_iterations:
        iteration += 1
        neighbors = get_neighbors(current_state, container_capacity)
    
        if not neighbors:
            print(f"No neighbors at iteration {iteration}")
            break
        
        best_neighbor = None
        best_neighbor_objective = current_objective
        
        for neighbor in neighbors:
            neighbor_objective = neighbor.objective()
            if neighbor_objective > best_neighbor_objective:
                best_neighbor = neighbor
                best_neighbor_objective = neighbor_objective
        
        if best_neighbor is None:
            print(f"Local maximum reached at iteration {iteration}")
            break
        
        current_state = best_neighbor
        current_objective = best_neighbor_objective
        objective_history.append(current_objective)
        
        if iteration % 50 == 0:
            print(f"Iteration {iteration}: Objective = {current_objective:.2f}, Containers = {len(current_state.containers)}")
    
    print(f"Finished at iteration {iteration}")
    print(f"Final objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")
    
    return current_state, iteration, objective_history

def hc_stochastic(initial: models.State, container_capacity: int, max_iterations: int = 1000) -> tuple:
    current_state = initial
    current_objective = current_state.objective()
    iteration = 0
    objective_history = [current_objective]
    
    print(f"Starting objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")

    while iteration < max_iterations:
        iteration += 1
        neighbors = get_neighbors(current_state, container_capacity)
    
        if not neighbors:
            print(f"No neighbors at iteration {iteration}")
            break
        
        better_neighbors = [n for n in neighbors if n.objective() > current_objective]
        
        if not better_neighbors:
            print(f"Local maximum reached at iteration {iteration} (no better neighbors)")
            break
        
        chosen_neighbor = random.choice(better_neighbors)
        current_state = chosen_neighbor
        current_objective = current_state.objective()
        objective_history.append(current_objective)

        if iteration % 50 == 0:
            print(f"Iteration {iteration}: Objective = {current_objective:.2f}, Containers = {len(current_state.containers)}")
    
    print(f"Finished at iteration {iteration}")
    print(f"Final objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")
    
    return current_state, iteration, objective_history

def hc_sideways_move(initial: models.State, container_capacity: int, max_iterations: int = 1000, max_sideways: int = 100) -> tuple:
    current_state = initial
    current_objective = current_state.objective()
    iteration = 0
    sideways_count = 0
    objective_history = [current_objective]
    
    print(f"Starting objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")
    print(f"Max sideways moves allowed: {max_sideways}")

    while iteration < max_iterations:
        iteration += 1
        neighbors = get_neighbors(current_state, container_capacity)
    
        if not neighbors:
            print(f"No neighbors at iteration {iteration}")
            break
        
        best_neighbor = None
        best_neighbor_objective = current_objective
        
        for neighbor in neighbors:
            neighbor_objective = neighbor.objective()
            if neighbor_objective > best_neighbor_objective:
                best_neighbor = neighbor
                best_neighbor_objective = neighbor_objective
        
        if best_neighbor is None:
            sideways_neighbors = [n for n in neighbors if n.objective() == current_objective]
            
            if sideways_neighbors and sideways_count < max_sideways:
                best_neighbor = random.choice(sideways_neighbors)
                best_neighbor_objective = current_objective
                sideways_count += 1
                if sideways_count % 10 == 0:
                    print(f"Iteration {iteration}: Sideways move ({sideways_count}/{max_sideways})")
            else:
                if sideways_count >= max_sideways:
                    print(f"Local maximum reached at iteration {iteration} (max sideways moves exceeded)")
                else:
                    print(f"Local maximum reached at iteration {iteration} (no sideways moves available)")
                break
        else:
            sideways_count = 0
        
        current_state = best_neighbor
        current_objective = best_neighbor_objective
        objective_history.append(current_objective)
        
        if iteration % 50 == 0:
            print(f"Iteration {iteration}: Objective = {current_objective:.2f}, Containers = {len(current_state.containers)}, Sideways = {sideways_count}")
    
    print(f"Finished at iteration {iteration}")
    print(f"Final objective: {current_objective:.2f}, Containers: {len(current_state.containers)}")
    print(f"Total sideways moves: {sideways_count}")
    
    return current_state, iteration, objective_history

def hc_random_restart(barang_list: list, container_capacity: int, num_restarts: int = 10, max_iterations: int = 1000) -> tuple:
    best_state = None
    best_objective = float('-inf')
    total_iterations = 0
    all_history = []
    restart_results = []
    
    print(f"Starting Random Restart Hill Climbing with {num_restarts} restarts")
    print(f"Max iterations per restart: {max_iterations}")
    print("="*60)
    
    for restart in range(num_restarts):
        print(f"\n--- RESTART {restart + 1}/{num_restarts} ---")
        
        initial_state = random_initial_state(barang_list, container_capacity)
        print(f"Initial objective: {initial_state.objective():.2f}, Containers: {len(initial_state.containers)}")
        
        final_state, iterations, history = hc_steepest_ascent(
            initial_state, 
            container_capacity, 
            max_iterations
        )
        
        total_iterations += iterations
        all_history.extend(history)
        
        restart_results.append({
            'restart': restart + 1,
            'initial_obj': initial_state.objective(),
            'final_obj': final_state.objective(),
            'improvement': final_state.objective() - initial_state.objective(),
            'iterations': iterations,
            'containers': len(final_state.containers)
        })
        
        if final_state.objective() > best_objective:
            best_state = final_state.copy()
            best_objective = final_state.objective()
            print(f">>> NEW BEST from restart {restart + 1}: {best_objective:.2f}")
    
    print("\n" + "="*60)
    print("RANDOM RESTART SUMMARY")
    print("="*60)
    df_restarts = pd.DataFrame(restart_results)
    print(df_restarts.to_string(index=False))
    
    print(f"\nBest objective found: {best_objective:.2f}")
    print(f"Best containers: {len(best_state.containers)}")
    print(f"Total iterations (all restarts): {total_iterations}")
    
    return best_state, total_iterations, all_history, restart_results

def simulated_annealing(initial_state: models.State, cont_cap: int, initial_temp: float = 100.0, 
                        alpha: float = 0.95, least_temp: float = 0.1, max_iter: int = 1000) -> tuple:
    
    curr_state = initial_state
    curr_objective = initial_state.objective()
    best_state = initial_state.copy()  # ← GANTI dari copy.deepcopy
    best_objective = curr_objective
    temp = initial_temp
    iter = 0
    history = []
    plot_p= []
    freq_stuck = 0

    print(f"Starting objective: {curr_objective:.2f}, Temperature: {temp:.2f}")

    while iter < max_iter and temp > least_temp:
        iter += 1

        neighbors = get_neighbors(curr_state, cont_cap)

        if not neighbors:
            break

        neighbor = random.choice(neighbors)
        next_objective = neighbor.objective()
        delta_e = next_objective - curr_objective

        if delta_e > 0:
            curr_state = neighbor
            curr_objective = next_objective
            plot_p.append(0)
        else:
            p = math.exp(delta_e / temp)
            plot_p.append(p)
            if p >= random.random():
                curr_state = neighbor
                curr_objective = next_objective
        
        if curr_objective > best_objective:
            best_state = curr_state.copy()  # ← GANTI dari copy.deepcopy
            best_objective = curr_objective

        history.append(curr_objective)
        if len(history) > 1 and history[-1] == history[-2]:
            freq_stuck+=1
        temp = max(temp * alpha, least_temp)
        print(f"Iteration {iter}: Objective = {curr_objective:.2f}, Containers = {len(curr_state.containers)}, Temperature = {temp:.3f}, P = {plot_p[iter-1]}")
        
        # if iter % 50 == 0:
        #     print(f"Iteration {iter}: Objective = {curr_objective:.2f}, Containers = {len(curr_state.containers)}, Temperature = {temp:.3f}")
        
    print(f"Finished at iteration {iter}")
    print(f"Best objective: {best_objective:.2f}, Containers: {len(best_state.containers)}")
    
    return best_state, iter, plot_p, freq_stuck, history
    return best_state, iter, history

def roulette_wheel_selection(population: list, fitness_values: list) -> models.State:
    min_fitness = min(fitness_values)
    if min_fitness < 0:
        adjusted_fitness = [f - min_fitness + 1 for f in fitness_values]
    else:
        adjusted_fitness = fitness_values
    
    total_fitness = sum(adjusted_fitness)
    if total_fitness == 0:
        return random.choice(population)
    
    probabilities = [f / total_fitness for f in adjusted_fitness]
    
    rand = random.random()
    cumulative = 0
    for i, prob in enumerate(probabilities):
        cumulative += prob
        if rand <= cumulative:
            return population[i]
    
    return population[-1]

def crossover(parent1: models.State, parent2: models.State, container_capacity: int) -> models.State:
    all_items_p1 = []
    for container in parent1.containers:
        all_items_p1.extend(container.barang)
    
    all_items_p2 = []
    for container in parent2.containers:
        all_items_p2.extend(container.barang)
    
    if len(all_items_p1) != len(all_items_p2):
        return parent1.copy()
    
    crossover_point = random.randint(1, len(all_items_p1) - 1)
    
    child_items = all_items_p1[:crossover_point] + all_items_p2[crossover_point:]
    
    seen = set()
    unique_items = []
    for item in child_items:
        if item.id not in seen:
            seen.add(item.id)
            unique_items.append(item)
    
    for item in all_items_p2:
        if item.id not in seen:
            unique_items.append(item)
            seen.add(item.id)
    
    return rebuild_state(unique_items, container_capacity)

def rebuild_state(barang_list: list, container_capacity: int) -> models.State:
    containers = []
    for barang in barang_list:
        packed = False
        for container in containers:
            if container.can_add(barang):
                container.add(barang)
                packed = True
                break
        if not packed:
            new_container = models.Container(container_capacity)
            new_container.add(barang)
            containers.append(new_container)
    return models.State(containers)

def mutate(state: models.State, container_capacity: int, mutation_rate: float = 0.1) -> models.State:
    if random.random() > mutation_rate:
        return state
    
    new_state = state.copy()
    
    if len(new_state.containers) < 2:
        return new_state
    
    mutation_type = random.choice(['move', 'swap'])
    
    if mutation_type == 'move':
        src_container_idx = random.randint(0, len(new_state.containers) - 1)
        if len(new_state.containers[src_container_idx].barang) == 0:
            return new_state
        
        item_idx = random.randint(0, len(new_state.containers[src_container_idx].barang) - 1)
        item = new_state.containers[src_container_idx].barang.pop(item_idx)
        
        dst_container_idx = random.randint(0, len(new_state.containers) - 1)
        if not new_state.containers[dst_container_idx].can_add(item):
            new_container = models.Container(container_capacity)
            new_container.add(item)
            new_state.containers.append(new_container)
        else:
            new_state.containers[dst_container_idx].add(item)
        
        new_state.containers = [c for c in new_state.containers if len(c.barang) > 0]
    
    elif mutation_type == 'swap':
        if len(new_state.containers) < 2:
            return new_state
        
        idx1 = random.randint(0, len(new_state.containers) - 1)
        idx2 = random.randint(0, len(new_state.containers) - 1)
        while idx1 == idx2:
            idx2 = random.randint(0, len(new_state.containers) - 1)
        
        if len(new_state.containers[idx1].barang) == 0 or len(new_state.containers[idx2].barang) == 0:
            return new_state
        
        item_idx1 = random.randint(0, len(new_state.containers[idx1].barang) - 1)
        item_idx2 = random.randint(0, len(new_state.containers[idx2].barang) - 1)
        
        item1 = new_state.containers[idx1].barang[item_idx1]
        item2 = new_state.containers[idx2].barang[item_idx2]
        
        new_state.containers[idx1].barang[item_idx1] = item2
        new_state.containers[idx2].barang[item_idx2] = item1
    
    return new_state

# ✅ PERBAIKAN: Hapus parameter initial_state, buat populasi random
def genetic_algorithm(barang_list: list, container_capacity: int, 
                     population_size: int = 50, 
                     generations: int = 100, 
                     mutation_rate: float = 0.1) -> tuple:
    """
    Genetic Algorithm untuk Bin Packing
    Setiap individu di populasi dibuat RANDOM untuk diversity
    
    Returns:
        (best_state, total_generations, max_fitness_history, avg_fitness_history)
    """
    
    print(f"Initialize population: {population_size} individuals (random assignment)")
    population = []
    for i in range(population_size):
        # ✅ Setiap individu dibuat RANDOM
        individual = random_initial_state(barang_list, container_capacity)
        population.append(individual)
    
    best_ever = None
    best_ever_fitness = float('-inf')
    max_fitness_history = []
    avg_fitness_history = []
    
    for generation in range(generations):
        fitness_values = [ind.objective() for ind in population]
        
        best_idx = fitness_values.index(max(fitness_values))
        best_in_generation = population[best_idx]
        best_fitness = fitness_values[best_idx]
        
        avg_fitness = sum(fitness_values) / len(fitness_values)
        
        if best_fitness > best_ever_fitness:
            best_ever = best_in_generation.copy()
            best_ever_fitness = best_fitness
        
        max_fitness_history.append(best_fitness)
        avg_fitness_history.append(avg_fitness)
        
        if generation % 10 == 0 or generation == generations - 1:
            print(f"Generation {generation + 1}: Best = {best_fitness:.2f}, Avg = {avg_fitness:.2f}, Containers = {len(best_in_generation.containers)}")
        
        new_population = []
        new_population.append(best_in_generation.copy())
        
        while len(new_population) < population_size:
            parent1 = roulette_wheel_selection(population, fitness_values)
            parent2 = roulette_wheel_selection(population, fitness_values)
            
            child = crossover(parent1, parent2, container_capacity)
            child = mutate(child, container_capacity, mutation_rate)
            
            new_population.append(child)
        
        population = new_population
    
    print(f"\nGenetic Algorithm finished")
    print(f"Best solution: {best_ever_fitness:.2f}")
    print(f"Containers used: {len(best_ever.containers)}")
    
    return best_ever, generations, max_fitness_history, avg_fitness_history