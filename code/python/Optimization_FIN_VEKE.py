RCP = "RCP0" # no climate change
#filename = "DATA/DATA.h5" # Test data from Central Finland with 3579 forest stands
#scenario = "NFS"
extension = "test" # some additional info to the saved output 

#import wget
import os
import pandas as pd
import sys
from python import MultiFunc_VEKE as MFO
import numpy as np
    
from importlib import reload
reload(MFO)
module_path=os.path.abspath(os.path.join(os.path.dirname(os.path.join("")), '..'))+"//"

# patch to remove prints in voila build
IS_VOILA = os.environ.get("VOILA_SERVER_URL") is not None
def print_local(s):
    if not IS_VOILA:
        print(s)
    
class OptGUI:
    
    def __init__(self,scenario,defined,data):
        
        
        self.scenario = scenario
        self.data = data
        self.defined = defined
        self.filename = data
        
        path_to_zip_file = module_path + "data/compressed/" + self.data
        directory_to_extract_to = module_path+"data"

        try:
            import zipfile
            with zipfile.ZipFile(path_to_zip_file, 'r') as zip_ref:
                zip_ref.extractall(directory_to_extract_to)
            print_local("Zip Extracted")
        except:
            print_local("Zip already existed")
        
        self.mfo = MFO.MultiFunctionalOptimization() 
        self.mfo.readData(module_path+"data/compressed/"+self.filename,#areaCol="AREA",
                     sampleRatio=1.,delimeter=",",spatial=self.filename[:-4]+".geojson"#"TUOMO.geojson" #If no sample ratio given, the ratio is assumed to be 1.
                    )
        self.columnTypes = {
            'i_Vm3':(float,"Relative to Area"),
            'Disc_income_1':(float,"Relative to Area"),
            'Disc_cash_flow_1':(float,"Relative to Area"),
            'Disc_PV_1':(float,"Relative to Area"),
            'Disc_income_3':(float,"Relative to Area"), 
            'Disc_cash_flow_3':(float,"Relative to Area"), 
            'Disc_PV_3':(float,"Relative to Area"),
            'DISC_1':(float,"Relative to Area"),
            'DISC_3':(float,"Relative to Area"),
            'Harvested_V':(float,"Relative to Area"),
            'Harvested_V_log_under_bark':(float,"Relative to Area"), 
            'Harvested_V_pulp_under_bark':(float,"Relative to Area"),
            'Harvested_V_under_bark':(float,"Relative to Area"), 
            'Biomass':(float,"Relative to Area"),
            'ALL_MARKETED_MUSHROOMS':(float,"Relative to Area"), 
            'BILBERRY':(float,"Relative to Area"), 
            'COWBERRY':(float,"Relative to Area"),
            'HSI_MOOSE':(float,"Relative to Area"),
            'CAPERCAILLIE':(float,"Relative to Area"), 
            'HAZEL_GROUSE':(float,"Relative to Area"), 
            'V_total_deadwood':(float,"Relative to Area"), 
            'N_where_D_gt_40':(float,"Relative to Area"),
            'prc_V_deciduous':(float,"Relative to Area"),
            'CARBON_SINK':(float,"Relative to Area"), 
            'CARBON_STORAGE_Update  ':(float,"Relative to Area"), 
            'Recreation':(float,"Relative to Area"),
            'Scenic':(float,"Relative to Area")
        }
        self.mfo.LOC = "FINN"
        self.mfo.unit={"V":"m<sup>3</sup>ha<sup>-1</sup>",
                   "i_Vm3":"m<sup>3</sup>ha<sup>-1</sup>",
                   'Disc_income_1':"€",
                   'Disc_cash_flow_1':"€",
                   'Disc_PV_1':"€",
                   'Disc_income_3':"€", 
                   'Disc_cash_flow_3':"€", 
                   'Disc_PV_3':"€",
                   "Harvested_V":"m<sup>3</sup>ha<sup>-1</sup>",
                   "Harvested_V_log_under_bark":"m<sup>3</sup>ha<sup>-1</sup>",
                   "Harvested_V_pulp_under_bark":"m<sup>3</sup>ha<sup>-1</sup>",
                   "Harvested_V_under_bark":"m<sup>3</sup>ha<sup>-1</sup>",
                   "MAIN_SP":"N/A",
                   "Age":"Metsän keski-ikä",
                   "AGE_ba":"Pohjapinta-alapainotettu metsän keski-ikä",
                   "SC": "Site class",
                   "Biomass":"kg ha<sup>-1</sup>",
                   "ALL_MARKETED_MUSHROOMS":"kg ha<sup>-1</sup>",
                   "BILBERRY":"kg ha$^-1$",
                   "COWBERRY":"kg ha<sup>-1</sup>",
                   "HSI_MOOSE":"% Sopiva elinympäristö",
                   "CAPERCAILLIE":"% Sopiva elinympäristö",
                   "HAZEL_GROUSE":"% Sopiva elinympäristö",
                   "V_total_deadwood":"m<sup>3</sup>ha<sup>-1</sup>",
                   "N_where_D_gt_40":"Yksilömäärä ha<sup>-1</sup>",
                   "prc_V_deciduous":"%",
                   "PEAT":"ha",
                   "clearcut":"%",
                   "CARBON_SINK":"kg C ha<sup>-1</sup>",
                   "CARBON_STORAGE_Update":"kg C ha<sup>-1</sup>",
                   "Recreation":"Yksikötön",
                   "Scenic":"Yksikötön"}
        
        self.mfo.unit_head={"V":"Puuston tilavuus",
                   "i_Vm3":"Puuston tilavuuskasvu",
                   "Harvested_V":"Korjattu tilavuus (kaikki)",
                   "Disc_income_1":"Diskontattu tulo  (1%)",
                   "Disc_cash_flow_1":"Diskontattu kassavirta (1%)",
                   "Disc_PV_1":"Diskontattu tuotannollinen arvo (1%)",
                   "Disc_income_3":"Diskontattu tulo  (3%)", 
                   "Disc_cash_flow_3":"Diskontattu kassavirta (3%)",
                   "Disc_PV_3":"Diskontattu tuotannollinen arvo (3%)",
                   "Harvested_V_log_under_bark":"Korjattu tilavuus  (tukki)",
                   "Harvested_V_pulp_under_bark":"Korjattu tilavuus  (kuitu)",
                   "Harvested_V_under_bark":"Korjattu tilavuus (kuoren alainen)",
                   "MAIN_SP":"Pääpuulaji",
                   "Age":"Metsän keski-ikä",
                   "AGE_ba":"Pohjapinta-alapainotettu metsän keski-ikä",
                   "SC": "Kasvupaikkaluokka",
                   "Biomass":"Biomassa",
                   "ALL_MARKETED_MUSHROOMS":"Kaupalliset sienet",
                   "BILBERRY":"Mustikka",
                   "COWBERRY":"Puolukka",
                   "HSI_MOOSE":"Hirven elinympäristön soveltuvuusindeksi",
                   "CAPERCAILLIE":"Metson elinympäristön soveltuvuusindeksi",
                   "HAZEL_GROUSE":"Pyyn elinympäristön soveltuvuusindeksi",
                   "V_total_deadwood":"Lahopuun tilavuus",
                   "N_where_D_gt_40":"Puut, joiden läpimitta on yli 40 cm",
                   "prc_V_deciduous":"Lehtipuiden tilavuuden osuus (%)",
                   "PEAT":"Turvemaiden pinta-ala",
                   "clearcut":"Avohakkuiden pinta-alan osuus (%)",
                   "CARBON_SINK":"Hiilinielu (päästö)",
                   "CARBON_STORAGE_Update":"Hiilivarasto (päästö)",
                   "Recreation":"Virkistysarvo",
                   "Scenic":"maiseman kauneus"}
        
        self.mfo.calculateTotalValuesFromRelativeValues(columnTypes=self.columnTypes)

        self.regimeClassNames = {"regimeClass0name":"CCF","regimeClass1name":"SA","regimeClass2name":"Broadleave"}
        self.regimeClassregimes = {"regimeClass0regimes":["CCF_3","CCF_4","BAUwGTR"],"regimeClass1regimes":["SA"],"regimeClass2regimes":["BAUwT_B", "BAUwT_5_B", "BAUwT_15_B", "BAUwT_30_B", "BAUwT_GTR_B"]}

        self.mfo.addRegimeClassifications(regimeClassNames = self.regimeClassNames,regimeClassregimes=self.regimeClassregimes)

        self.mfo.finalizeData(initialRegime="initial_state")

        
        if self.scenario == 'BDS':
            
            self.wood_production_bioenergy = { 
            
            "Discounted_NPV_3" : ["Diskontattu (3%) kassavirta (€/ha)",
                            "Disc_cash_flow_3",
                            "max","sum","areaWeightedAverage","TEXT FOR HOVERING NPV"],
            
            # Harvested roundwood - maximise (even flow)
            "Average_Harvested_V" : ["Hakkuukertymä (Tukki + Kuitu) (m3/ha/v)",
                                     "Harvested_V",
                                     "max","min","areaWeightedAverage","TEXT FOR HOVERING AVG Harv V"]
            

            #"Discounted_NPV_3" : ["Diskointi revenue (€)",
            #                         "DISC_3",
            #                         "max","lastYear","areaWeightedAverage","TEXT FOR HOVERING NPV"],
            # 
            
            }
            
            #self.game = {
            # HSI moose - maximise       
            #"Sum_Total_HSI_MOOSE": ["Total habitat index for MOOSE (max average over all years)",
            #                       "Total_HSI_MOOSE",
            #                       "max","average","sum","TEXT FOR HOVERING HSI MOOSE"],
            # HSI hazel grouse - maximise
            #"Sum_Total_HAZEL_GROUSE": ["Total habitat index for HAZEL_GROUSE (max average over yrs)",
            #                       "Total_HAZEL_GROUSE",
            #                       "max","average","sum","TEXT FOR HOVERING AVG Hazel Grouse"],
            # HSI carpercaillie - maximise
            #"Sum_Total_CAPERCAILLIE": ["Total habitat index for CAPERCAILLIE (max average over yrs)",
            #                       "Total_CAPERCAILLIE",
            #                       "max","average","sum","TEXT FOR HOVERING AVG Capercaillie"]
            #}
            
            self.recreation = {
            # Recreation index - maximise
            "Sum_Total_Recreation" : ["Virkistysarvo ( / ha)",
                                      "Total_Recreation",
                                      "max","min","areaWeightedAverage",'Total_rec Hovering'],
            }
            
            self.biodiversity = {

            "Carbon_storage" : ["Hiilivarasto (kg/ha)",
                        "CARBON_STORAGE_Update",
                        "max","lastYear","areaWeightedAverage", "TEXT FOR HOVERING Carbon"],
   
            # Deadwood - target 2050, increase by XX%
            "relative_Amount_Deadwood_2050" : ["Lahopuu 2050 mennessä (kertaa suhteessa vuoteen 2024)",
                                               "Relative_Total_V_total_deadwood",
                                               "max","targetYearWithSlope","sum",2050,"TEXT FOR HOVERING AVG DW _2050"],
            # Average age - target 2100, increase by XX%
            "Average_Age": ["Metsäikä (kertaa, suhteessa vuoteen 2024)",
                                              "Relative_Age",
                                              "max","targetYear","sum",2115],
            # Deciduous tree volume - target 2050, increase by XX% 
            #"relative_prc_V_deciduous_2050": ["Lehtipuiden osuus vuoteen 2050 mennessä (kertaa suhteessa vuoteen 2024)",
            #                                  "Relative_Total_prc_V_deciduous",
            #                                  "max","targetYearWithSlope","sum",2050,"TEXT FOR HOVERING total % V deciduous"],

                }
            
            
            self.objectives = {
                      **self.wood_production_bioenergy,
                      **self.biodiversity,
                      **self.recreation
            }
            
            print_local("objectives for BDS loaded")
            
            
        self.initialValues = {"Total_i_Vm3":107*10**6 / 19,               # from National Forest Policy            
                         "Total_Harvested_V": 72.3*10**6 / 19,       # from National Forest Policy 
                         "Total_Biomass": 2.9*10**6 / 19,            # from National Forest Policy  
                         "Total_CARBON_SINK" : 34.1*10**6 / 19,      # from National Forest Policy  
                                                    
                         "SA_forests" : 0.106,     # from ForestStatistics 2018
                         "CCF_forests" : 0.015,    # from ForestStatistics 2018
                         "BAUwGTR_forests":0.015}  # from ForestStatistics 2018    
        if defined == True:
            self.OBJECTIVES()

    def OBJECTIVES(self):
    
        self.mfo.defineObjectives(self.objectives,initialValues = self.initialValues)

        self.CCFregimes = [regime for regime in self.mfo.regimes if "CCF" in regime] + ["SA"]

        self.constraintTypes = {"CCFonPeat":["Allowed regimes","Turvemetsissä käytetään vain jatkuvaa kasvatusta",self.CCFregimes,"PEAT"]}

        self.mfo.defineConstraints(self.constraintTypes)

        self.mfo.calculateObjectiveRanges(debug=False)

        self.mfo.showGUI(debug=False)

        
##FIXING ISSUE WITH JUPYTER -- may not be needed once plotly.py gets updated.
### FIX ISSUE WITH WIDGET -- 
def fix_widget_error():
    """
    Fix FigureWidget - 'mapbox._derived' Value Error.
    Adopted from: https://github.com/plotly/plotly.py/issues/2570#issuecomment-738735816
    """
    import shutil
    import pkg_resources

    pkg_dir = os.path.dirname(pkg_resources.resource_filename("plotly", "plotly.py"))

    basedatatypesPath = os.path.join(pkg_dir, "basedatatypes.py")

    backup_file = basedatatypesPath.replace(".py", "_bk.py")
    shutil.copyfile(basedatatypesPath, backup_file)

    # read basedatatypes.py
    with open(basedatatypesPath, "r") as f:
        lines = f.read()

    find = "if not BaseFigure._is_key_path_compatible(key_path_str, self.layout):"

    replace = """if not BaseFigure._is_key_path_compatible(key_path_str, self.layout):
                if key_path_str == "mapbox._derived":
                    return"""

    # add new text
    lines = lines.replace(find, replace)

    # overwrite old 'basedatatypes.py'
    with open(basedatatypesPath, "w") as f:
        f.write(lines)

# fix_widget_error()
