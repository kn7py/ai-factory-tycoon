# -*- coding: utf-8 -*-
"""Simulacao de progressao: Ponte de Inferencia, Criostase Quantica, Laboratorio Neural.

Replica as formulas de EconomyService.computeRates e MachineConfig (custos/efeitos)
para varios cenarios de coresTotal e renascimentos, e calcula tempo de payback
(custo / ganho de tokens/s) do nivel 1 (e niveis 1..5) de cada maquina.
"""
import math

# ---- Config das 3 maquinas (MachineConfig) ----
MACHINES = {
    "ponteInferencia": {"CostBase": 60000, "Growth": 1.20, "StartLevel": 0,
                        "DataToTokensPerLevel": 0.30},
    "criostase": {"CostBase": 500000, "Growth": 1.25, "StartLevel": 0,
                  "TokensPerLevel": 0.05},
    "laboratorioNeural": {"CostBase": 1800000, "Growth": 1.28, "StartLevel": 0,
                           "ResearchTokenPerLevel": 0.01},
}

def get_cost(cfg, level):
    exponent = max(0, level - cfg["StartLevel"])
    return math.floor(cfg["CostBase"] * (cfg["Growth"] ** exponent))

# ---- FactoryConfig ----
def factory_level_from_xp(xp):
    level = 1
    spent = 0
    need = int(500 * (1.35 ** level))
    while level < 40 and xp >= spent + need:
        spent += need
        level += 1
        need = int(500 * (1.35 ** level))
    return level

def factory_bonus_mult(level):
    mult = 1 + 0.02 * level
    milestones = {25: 0.10, 30: 0.25, 35: 0.15, 40: 0.25}
    for lvl, b in milestones.items():
        if level >= lvl:
            mult += b
    return mult

# ---- Helpers MachineConfig ----
def research_node_count(data):
    return data.get("researchNodes", 0)

def crio_token_bonus(level):
    if level <= 0:
        return 0
    return level * 0.05

def lab_token_bonus(level, data):
    if level <= 0:
        return 0
    return level * 0.01 * research_node_count(data)

# ---- Baseline de maquinas por cenario ----
# mid-game razoavel: mesa 5, esteira 4, gpuBasica 3, servidor 4, robo 2, gpuNeural 2,
# gpuAvancada 1, roteador 1, braco 2, dataLake 1, fazendaSolar 1, amplificador 1
BASE_MACHINES = {
    "mesa": 5, "esteira": 4, "gpuBasica": 3, "servidor": 4,
    "gpuAvancada": 1, "robo": 2, "gpuNeural": 2, "gpuSingularidade": 0,
    "dataLake": 1, "bracoMecanico": 2, "roteador": 1, "reatorFusao": 0,
    "amplificadorQuantum": 1, "estacaoEquipe": 1,
    "ponteInferencia": 0, "criostase": 0, "laboratorioNeural": 0,
    "fazendaSolar": 1, "orquestradorEnxame": 0, "aceleradorPlasma": 0,
    "nucleoAntimateria": 0,
}

def make_data(cores, rebirths, factory_xp, model_level, research_nodes, machines):
    return {
        "coresTotal": cores,
        "rebirths": rebirths,
        "factoryXp": factory_xp,
        "modelLevel": model_level,
        "researchNodes": research_nodes,
        "machines": dict(machines),
        "passes": {},
        "rebirthUpgrades": {},
    }

def compute_rates(data):
    m = data["machines"]
    up = data.get("rebirthUpgrades", {})
    passes = data.get("passes", {})
    core_mult = 1 + 0.10 * data["coresTotal"]
    factory_level = factory_level_from_xp(data["factoryXp"])
    factory_mult = factory_bonus_mult(factory_level)
    mesa_level = max(1, m.get("mesa", 1))
    click = (1 + 0.5 * (mesa_level - 1)) * (1.25 if up.get("click25") else 1) * core_mult
    # research node coletaOtimizada
    # assume all 9 nodes owned -> hasNode coletaOtimizada true
    click *= 1.15
    esteira = 0
    if m.get("esteira", 0) >= 1:
        esteira = (1 + 0.8 * (m["esteira"] - 1)) * (1.25 if up.get("esteira25") else 1)
    robots = max(0, m.get("robo", 0) + data.get("extraRobots", 0) + (1 if passes.get("vip") else 0))
    braco = m.get("bracoMecanico", 0) * 2
    data_per_sec = (esteira + robots + braco) * (1 + 0.10 * m.get("gpuBasica", 0)) * core_mult
    data_per_sec *= 1.20  # esteiraNeural
    if passes.get("x2Data"):
        data_per_sec *= 2
    if passes.get("vip"):
        data_per_sec *= 1.25
    # solar
    solar_lvl = m.get("fazendaSolar", 0)
    if solar_lvl > 0:
        data_per_sec *= 1 + solar_lvl * 0.08
    # antimateria data
    anti_lvl = m.get("nucleoAntimateria", 0)
    if anti_lvl > 0:
        data_per_sec *= 1 + anti_lvl * 0.04
    # doca/antena (floor) - ignore unless floor active; assume no floor for this sim
    model_mult = 1 + 0.05 * data["modelLevel"]  # ModelConfig.totalBonus approx
    gpu_mult = (1 + 0.25 * m.get("gpuAvancada", 0)) * (1 + 0.40 * m.get("gpuNeural", 0)) * (1 + 1.00 * m.get("gpuSingularidade", 0))
    roteador_mult = 1 + 0.02 * m.get("roteador", 0) * data["modelLevel"]
    tipos_ativos = 0
    if m.get("amplificadorQuantum", 0) > 0:
        for k, v in m.items():
            if v and v > 0:
                tipos_ativos += 1
    amp_bonus = 0
    if m.get("amplificadorQuantum", 0) > 0 and tipos_ativos > 0:
        amp_bonus = m["amplificadorQuantum"] * 0.005 * tipos_ativos
    amp_mult = 1 + amp_bonus
    tokens_per_sec = m.get("servidor", 0) * 2.5 * gpu_mult * roteador_mult * amp_mult * model_mult * core_mult * factory_mult
    # swarm
    swarm = 0
    if m.get("orquestradorEnxame", 0) > 0 and robots > 0:
        swarm = m["orquestradorEnxame"] * 0.03 * robots
    if swarm > 0:
        tokens_per_sec *= 1 + swarm
    tokens_per_sec *= 1.15  # inferencia
    tokens_per_sec *= 1.20  # compressao
    tokens_per_sec *= 1.25  # cluster
    if passes.get("x2Tokens"):
        tokens_per_sec *= 2
    if passes.get("vip"):
        tokens_per_sec *= 1.25
    # overclock not active in baseline
    # antimateria tokens
    if anti_lvl > 0:
        tokens_per_sec *= 1 + anti_lvl * 0.08
    # Ponte de Inferencia
    ponte_cfg = MACHINES["ponteInferencia"]
    ponte_lvl = m.get("ponteInferencia", 0)
    if ponte_lvl > 0:
        tokens_per_sec += data_per_sec * ponte_lvl * ponte_cfg["DataToTokensPerLevel"]
    # Criostase
    crio_lvl = m.get("criostase", 0)
    crio_bonus = crio_token_bonus(crio_lvl)
    if crio_bonus > 0:
        tokens_per_sec *= 1 + crio_bonus
    # Laboratorio
    lab_lvl = m.get("laboratorioNeural", 0)
    lab_bonus = lab_token_bonus(lab_lvl, data)
    if lab_bonus > 0:
        tokens_per_sec *= 1 + lab_bonus
    return click, data_per_sec, tokens_per_sec

# ---- Cenarios ----
SCENARIOS = [
    ("cores0_reb0", 0, 0, 5000, 1, 9),
    ("cores3_reb0", 3, 0, 5000, 1, 9),
    ("cores6_reb1", 6, 1, 15000, 3, 9),
    ("cores6_reb3", 6, 3, 30000, 5, 9),
    ("cores10_reb5", 10, 5, 60000, 7, 9),
]

def run_scenario(name, cores, rebirths, factory_xp, model_level, research_nodes):
    machines = dict(BASE_MACHINES)
    data = make_data(cores, rebirths, factory_xp, model_level, research_nodes, machines)
    _, base_dps, base_tps = compute_rates(data)
    print(f"\n=== {name}: cores={cores} rebirths={rebirths} factoryLvl={factory_level_from_xp(factory_xp)} modelLvl={model_level} researchNodes={research_nodes} ===")
    print(f"  baseline data/s={base_dps:.2f}  tokens/s={base_tps:.2f}")
    for mid in ["ponteInferencia", "criostase", "laboratorioNeural"]:
        cfg = MACHINES[mid]
        # ganho nivel 1
        m2 = dict(machines)
        m2[mid] = 1
        d2 = make_data(cores, rebirths, factory_xp, model_level, research_nodes, m2)
        _, dps2, tps2 = compute_rates(d2)
        gain = tps2 - base_tps
        cost1 = get_cost(cfg, 1)
        payback = (cost1 / gain) if gain > 0 else float("inf")
        print(f"  {mid}: custo Nv1={cost1:,}  ganho tokens/s={gain:.3f}  payback={payback/3600:.2f}h  (min={payback/60:.1f}min)")
        # niveis 1..5
        gains = []
        for lvl in range(1, 6):
            mm = dict(machines)
            mm[mid] = lvl
            dd = make_data(cores, rebirths, factory_xp, model_level, research_nodes, mm)
            _, _, tt = compute_rates(dd)
            gains.append(tt - base_tps)
        print(f"     ganhos Nv1..5 (tokens/s acima do baseline): " + ", ".join(f"{g:.2f}" for g in gains))
        # payback cumulativo do nivel 5
        cost5 = get_cost(cfg, 5)
        gain5 = gains[-1]
        pay5 = (cost5 / gain5) if gain5 > 0 else float("inf")
        print(f"     custo Nv5={cost5:,}  ganho Nv5={gain5:.2f}  payback Nv5={pay5/3600:.2f}h")

def main():
    for name, cores, rebirths, fxp, mlvl, rnodes in SCENARIOS:
        run_scenario(name, cores, rebirths, fxp, mlvl, rnodes)

if __name__ == "__main__":
    main()
print("\nFim da simulacao.")
