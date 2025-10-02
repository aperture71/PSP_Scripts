import os
os.environ["CEA_USE_LEGACY"] = '1'

import CEA_Wrap as CEA
import math

thrust = 3792.91

# Unit conversions
bar_to_psi = 100000
m_to_in = 39.37

# Cryogenic fuels
ch4 = CEA.Fuel("CH4(L)", 111.51) 
lox = CEA.Oxidizer("O2(L)", 90.2)


problem1 = CEA.RocketProblem(pressure=200, materials=[ch4, lox], o_f=2.7, pip=16)
results = problem1.run()

print("Stoichiometric, cryogenic rocket")
exit_pressure    = results.p
chamber_pressure = results.c_p
exit_cp          = results.cp
chamber_cp       = results.c_cp
exit_isp         = results.isp
throat_isp       = results.t_isp
c_star           = results.cstar
cf               = results.cf
temp             = results.c_t
a_e              = results.ae

print("\t\tChamber\t\tExit")
print("Pressures (bar):", chamber_pressure, exit_pressure)
print("Cp (kJ/(kg*K):", chamber_cp, exit_cp)
print("Isp (s):", throat_isp, exit_isp)
print("C_STAR: ", c_star)
print("CF: ", cf)
print("Chamber temp: ", temp)
print("Ae/At: ", a_e)

print("\nCalculations:")

chamber_pressure *= bar_to_psi

mdot = thrust / (c_star * cf * .9**2)
At = thrust / (cf * chamber_pressure *.9)

print(f"Mass flow rate: {mdot:.3f}")
print(f"Throat area: {At:.3f}")

Ae = At * a_e
print(f"Area exhaust: {Ae:.3f}")

throat_diameter = 2 * math.sqrt(At/math.pi)
print(f"Throat diameter: {throat_diameter * m_to_in}")

De = 2 * math.sqrt(Ae / math.pi)
print(f"Exit diameter: {De*m_to_in}")

L_star = 35
L_star /= m_to_in

print(f"L* = {L_star:.3f}")


rf5 = 0.382 * throat_diameter
theta_n = 1

t5 = math.atan(-1/(math.tan(theta_n)))