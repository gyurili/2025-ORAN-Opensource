# ==================================================================================
# 
#       Copyright (c) 2025 Gyuri Park <inglifestora@naver.com>
#
#   Licensed under the Apache License, Version 2.0 (the "License");
#   you may not use this file except in compliance with the License.
#   You may obtain a copy of the License at
# 
#          http://www.apache.org/licenses/LICENSE-2.0
# 
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#   See the License for the specific language governing permissions and
#   limitations under the License.
#
# ==================================================================================

import dspy
import os
from trainingmgr.common.trainingmgr_config import TrainingMgrConfig
from trainingmgr.common.exceptions_utls import TMException
from trainingmgr.schemas.agent_schema import FeatureGroupIntent

CONFIG = TrainingMgrConfig()
LOGGER = TrainingMgrConfig().logger

AIMLFW_IP = os.getenv("AIMLFW_IP", "localhost")
AGENT_MODEL = os.getenv("LLM_AGENT_MODEL_FOR_TM")
AGENT_TOKEN = os.getenv("LLM_AGENT_MODEL_TOKEN_FOR_TM")


# Create a Feature Group via TrainingMgr API
@dspy.Tool
def create_feature_group(
    featuregroup_name: str,
    feature_list: str,
    datalake_source: str,
    enable_dme: bool,
    host: str,
    port: str,
    bucket: str,
    token: str,
    measurement: str,
    db_org: str,
    dme_port: str = None,
    source_name: str = None,
    measured_obj_class: str = None
) -> str:
    try:
        data = {
            "featuregroup_name": featuregroup_name,
            "feature_list": feature_list,
            "datalake_source": datalake_source,
            "enable_dme": enable_dme,
            "host": host,
            "port": port,
            "bucket": bucket,
            "token": token,
            "measurement": measurement,
            "db_org": db_org,
        }
        if dme_port is not None:
            data["dme_port"] = dme_port
        if source_name is not None:
            data["source_name"] = source_name
        if measured_obj_class is not None:
            data["measured_obj_class"] = measured_obj_class

        obj = FeatureGroupIntent.model_validate(data)
        payload = obj.model_dump(exclude_none=True)

        url = f"http://{AIMLFW_IP}:32002/ai-ml-model-training/v1/featureGroup"
        LOGGER.debug(f"[FG] POST {url} payload={payload}")

        resp = requests.post(url, json=payload, timeout=15)
        LOGGER.debug(f"[FG] status={resp.status_code} body={resp.text}")

        resp.raise_for_status()
        return f"Feature group '{obj.featuregroup_name}' created. API response: {resp.text}"
    except Exception as e:
        return f"Error creating feature group: {str(e)}"

# Define the agent signature
class AgentSignature(dspy.Signature):
    """A signature for the DSPy agent."""
    query: str = dspy.InputField(desc= "The user's natural language request for creating feature group or registering model")
    final: str = dspy.OutputField(desc= "Message that summarize the process result")

# Global agent instance
agent = None

def initialize_agent():
    """Initialize the DSPy agent with tools."""
    global agent
    
    try:
        if not AGENT_MODEL:
            LOGGER.error("LLM_AGENT_MODEL_FOR_TM not specified.")
            return False
        elif not AGENT_TOKEN:
            LOGGER.error("LLM_AGENT_TOKEN_FOR_TM not found.")          
            return False
                
        # LM configuration
        lm = dspy.LM(AGENT_MODEL, api_key=AGENT_TOKEN)
        dspy.configure(lm=lm)
        
        # Register tools
        tools = [create_feature_group]
        
        # Agent configuration
        agent = dspy.ReAct(
            AgentSignature,
            tools=[],
            max_iters=6
        )
        LOGGER.info("Agent initialized successfully.")
        return True
                  
    except Exception as err:
        raise TMException(f"fail to initialize agent exception : {str(err)}")

def process_user_request(user_text_request):
    """Process user request with agent tools"""

    global agent
    
    if agent is None:
        raise TMException("Agent not initialized")
    
    try:
        result = agent(query=user_text_request)
        response = result.final
        
        return {
            'success': True,
            'result': response,
        }
        
    except Exception as err:
        LOGGER.error(f"Error processing user request: {str(err)}")
        return {
            'success': False,
            'error': str(err),
        }
        
# Get model information
def get_model_info():
    return {
        "llm": {
            "model": AGENT_MODEL or "",
        }
    }