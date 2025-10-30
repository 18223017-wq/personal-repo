class Barang:
    def __init__(self, id: str, ukuran: int):
        self.id = id
        self.ukuran = int(ukuran)

class Container:
    def __init__(self, kapasitas: int):
        self.kapasitas = int(kapasitas)
        self.barang = []

    @property
    def digunakan(self):
        return sum(b.ukuran for b in self.barang)

    @property
    def sisa(self):
        return self.kapasitas - self.digunakan
    
    @property
    def utilisasi(self):
        if self.kapasitas == 0:
            return 0.0
        return self.digunakan / self.kapasitas

    def can_add(self, barang: Barang) -> bool:
        return barang.ukuran <= self.sisa

    def add(self, barang: Barang) -> bool:
        if self.can_add(barang):
            self.barang.append(barang)
            return True
        return False
    
    def hapus(self, barang: Barang) -> bool:
        if barang in self.barang:
            self.barang.remove(barang)
            return True
        return False
    
    def hapus_id(self, id_barang: str) -> Barang:
        for i, b in enumerate(self.barang):
            if b.id == id_barang:
                return self.barang.pop(i)
        return None
    
    def kosong(self) -> bool:
        return len(self.barang) == 0
    
    def valid(self) -> bool:
        return self.digunakan <= self.kapasitas
    
    def salin(self):
        kontainer_baru = Container(self.kapasitas)
        for barang in self.barang:
            barang_baru = Barang(barang.id, barang.ukuran)
            kontainer_baru.barang.append(barang_baru)
        return kontainer_baru
    
    def __str__(self):
        lines = [f"Kontainer (Total: {self.digunakan}/{self.kapasitas}):"]
        for b in self.barang:
            lines.append(f"  {b.id} ({b.ukuran})")
        return "\n".join(lines)
    
    def __repr__(self):
        return f"Container(kapasitas={self.kapasitas}, digunakan={self.digunakan}, jumlah_barang={len(self.barang)})"

class State:
    def __init__(self, containers):
        self.containers = containers

    def objective(self):
        EXCESS_PENALTY = -10000
        if not self.containers:
            return EXCESS_PENALTY
        
        num_containers = len(self.containers)
        total_utilization = 0
        
        for c in self.containers:
            if c.digunakan > c.kapasitas:
                return EXCESS_PENALTY
            total_utilization += c.utilisasi
        
        avg_utilization = total_utilization / num_containers
        
        return avg_utilization - num_containers
    
    def is_valid(self) -> bool:
        for c in self.containers:
            if not c.valid():
                return False
        return True
    
    def num_containers(self) -> int:
        return len(self.containers)
    
    def avg_utilization(self) -> float:
        if not self.containers:
            return 0.0
        total = sum(c.utilisasi for c in self.containers)
        return total / len(self.containers)
    
    def total_items(self) -> int:
        return sum(len(c.barang) for c in self.containers)
    
    def copy(self):
        new_containers = [c.salin() for c in self.containers]
        return State(new_containers)
    
    def __str__(self):
        result = [f"Total Kontainer Digunakan: {len(self.containers)}"]
        result.append(f"Rata-rata Utilisasi: {self.avg_utilization()*100:.2f}%")
        result.append(f"Nilai Objektif: {self.objective():.2f}")
        result.append("")
        for i, c in enumerate(self.containers, start=1):
            result.append(f"Kontainer {i} (Total: {c.digunakan}/{c.kapasitas}, Utilisasi: {c.utilisasi*100:.2f}%):")
            for b in c.barang:
                result.append(f"  {b.id} ({b.ukuran})")
        return "\n".join(result)
    
    def __repr__(self):
        return f"State(containers={len(self.containers)}, objective={self.objective():.2f})"