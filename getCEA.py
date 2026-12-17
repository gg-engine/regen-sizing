def runCEA(Params, gas):

    from rocketcea.cea_obj_w_units import CEA_Obj
    from rocketcea.cea_obj import add_new_fuel
    
    fuel_card = f"""
    fuel C2H5OH(L)   C 2 H 6 O 1     wt%={(1-Params.water_percentage):.4f}
     h,cal=-66370.0  t(k)=298.15
    fuel water       H 2.0 O 1.0     wt%={Params.water_percentage:.4f}
     h,cal=-68308.0  t(k)=298.15     rho,g/cc=0.9998
    """

    fuel_name = "fuel"
    add_new_fuel(fuel_name, fuel_card)

    # CEA Object C
    C = CEA_Obj(oxName="LOX", fuelName=fuel_name)
    s = C.get_full_cea_output(Pc=1000.0, MR=6.0, eps=40.0, short_output=1)
    print(s)

    Cp, visc, cond, Pr = C.get_Chamber_Transport(Pc=Params.P_c, MR=Params.MR, eps=40.0, frozen=1)

    

    return [Params, Gas]
