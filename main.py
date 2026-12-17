from types import SimpleNamespace
from getCEA import runCEA

Params = SimpleNamespace()
Gas = SimpleNamespace()

fuels = ['isopropyl_alcohol', 'ethanol', 'kerosene', 'methane']
water_percentages = [1, 25, 0, 0] 
MRs = [1, 1.1, 2.0, 2.8]
inlet_temps = [300, 300, 300, 120] #K
Params.fuel_index = 0

Params.P_cMR = MRs[Params.fuel_index]
Params.P_cfuel = fuels[Params.fuel_index]
Params.water_percentage = water_percentages[Params.fuel_index]
Params.inlet_temp = inlet_temps[Params.fuel_index]

Params.Thrust = 1000 * 4.44822 # lbs * N/lbs = N
Params.P_c = 55e5  #Pa
Params.eta_c_star = 0.95
Params.eta_c_tau = 0.98



material = 'copper'

[Params, Gas] = runCEA(Params, Gas) 
# CEA Function
# Geometry Generation
# Get material properties - roughness (depends on machining strategy), conductivity, 
# heat balance
