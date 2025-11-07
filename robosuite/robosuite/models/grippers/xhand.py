"""
Dexterous hands for GR1 robot.
"""
import numpy as np

from robosuite.models.grippers.gripper_model import GripperModel
from robosuite.utils.mjcf_utils import xml_path_completion

class XHandLeftHand(GripperModel):
    """
    Dexterous left hand of GR1 robot
    """

    def __init__(self, idn=0):
        super().__init__(xml_path_completion("grippers/xhand_left_hand.xml"), idn=idn)

    def format_action(self, action):
        # 6维输入映射到12个关节
        # 映射关系：
        # action[0] -> 拇指弯曲 (3个关节)
        # action[1] -> 拇指旋转 (2个关节)  
        # action[2] -> 食指 (3个关节)
        # action[3] -> 中指 (2个关节)
        # action[4] -> 无名指 (2个关节)
        # action[5] -> 小指 (2个关节)
        assert len(action) == 6
        action = np.array(action)
        
        # 创建12维输出
        output = np.zeros(12)
        
        # 拇指：3个关节
        output[0] = action[0]  # thumb_bend
        output[1] = action[1]  # thumb_rota1
        output[2] = action[1]  # thumb_rota2 (与rota1同步)
        
        # 食指：3个关节  
        output[3] = action[2]  # index_bend
        output[4] = action[2]  # index_rota1 (与bend同步)
        output[5] = action[2]  # index_rota2 (与bend同步)
        
        # 中指：2个关节
        output[6] = action[3]  # middle1
        output[7] = action[3]  # middle2 (与middle1同步)
        
        # 无名指：2个关节
        output[8] = action[4]  # ring1
        output[9] = action[4]  # ring2 (与ring1同步)
        
        # 小指：2个关节
        output[10] = action[5]  # pinky1
        output[11] = action[5]  # pinky2 (与pinky1同步)
        
        return output
    
    @property
    def init_qpos(self):
        return np.array([0.0] * 12)

    @property
    def grasp_qpos(self):
        return {
            -1: np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),  # 张开 - 6维
            1: np.array([
                1.832,  # 拇指弯曲
                1.57,   # 拇指旋转
                0.174,  # 食指
                1.919,  # 中指  
                1.919,  # 无名指
                1.919   # 小指
            ]),  # 闭合 - 6维
        }

    @property
    def speed(self):
        return 0.15

    @property
    def dof(self):
        return 6  # 6维控制

    @property
    def _important_geoms(self):
        return {
            "left_finger": [
                "l_thumb_bend_col",
                "l_thumb_rota1_col",
                "l_thumb_rotaback1_col",
                "l_thumb_rota2_col",
                "l_thumb_rotaback2_col",
                "l_thumb_tip_col",
            ],
            "right_finger": [
                "l_index_bend_col",
                "l_index_rota1_col",
                "l_index_rotaback1_col",
                "l_index_rota2_col",
                "l_index_rotaback2_col",
                "l_index_tip_col",
                "l_middle1_col",
                "l_middle_back1_col",
                "l_middle2_col",
                "l_middle_back2_col",
                "l_middle_tip_col",
                "l_ring1_col",
                "l_ring_back1_col",
                "l_ring2_col",
                "l_ring_back2_col",
                "l_ring_tip_col",
                "l_pinky1_col",
                "l_pinky_back1_col",
                "l_pinky2_col",
                "l_pinky_back2_col",
                "l_pinky_tip_col",
            ],
            "left_fingerpad": [
                "l_thumb_bend_col",
                "l_thumb_rota1_col",
                "l_thumb_rotaback1_col",
                "l_thumb_rota2_col",
                "l_thumb_rotaback2_col",
                "l_thumb_tip_col",
            ],
            "right_fingerpad": [
                "l_index_bend_col",
                "l_index_rota1_col",
                "l_index_rotaback1_col",
                "l_index_rota2_col",
                "l_index_rotaback2_col",
                "l_index_tip_col",
                "l_middle1_col",
                "l_middle_back1_col",
                "l_middle2_col",
                "l_middle_back2_col",
                "l_middle_tip_col",
                "l_ring1_col",
                "l_ring_back1_col",
                "l_ring2_col",
                "l_ring_back2_col",
                "l_ring_tip_col",
                "l_pinky1_col",
                "l_pinky_back1_col",
                "l_pinky2_col",
                "l_pinky_back2_col",
                "l_pinky_tip_col",
            ],
        }