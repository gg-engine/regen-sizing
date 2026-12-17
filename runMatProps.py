import json
import numpy as np

with open("stored_properties/mat_props.json", "r", encoding="utf-8") as f:
    mat_props = json.load(f)

def runMatProps(material, property, temperature=None):

    prop_data = mat_props["materials"][material][property]

    if property == "thermal_conductivity":

        T_list = [x["temperature"] for x in prop_data]
        k_list = [x["conductivity"] for x in prop_data]

        k = np.interp(temperature, T_list, k_list)

        return k

    if property == "surface_roughness":

        return prop_data

