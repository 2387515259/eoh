from eoh import eoh
from eoh.utils.getParas import Paras

# Parameter initilization #
paras = Paras() 

# Set parameters #
paras.set_paras(method = "eoh",    # ['ael','eoh']
                problem = "tsp_construct", #['tsp_construct','bp_online']
                llm_api_endpoint = "api.deepseek.com", # set your LLM endpoint
                llm_api_key = "sk-4eaa3d5144b74aceb9304d4c2c7e0a30",   # set your key
                llm_model = "deepseek-chat",
                ec_pop_size = 10, # number of samples in each population
                ec_n_pop = 20,  # number of populations
                exp_n_proc = 3,  # multi-core parallel
                ec_operators = ['e1','e2','m1','m2','m3'],  # 添加m3
                exp_debug_mode = False)
                
                # ec_operator_weights = [1,1,1,1,1])

# initilization
evolution = eoh.EVOL(paras)

# run 
evolution.run()