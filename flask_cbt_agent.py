import time
import json
import os
from datetime import datetime
from openai import OpenAI
from flask import Flask, request, jsonify, session
from flask_cors import CORS
import uuid

app = Flask(__name__)
CORS(app)  # 启用CORS以允许前端跨域请求
# app.secret_key = 'cbt_agent_secret_key'  # 用于session加密

# 设置session过期时间为1小时
app.config['PERMANENT_SESSION_LIFETIME'] = 3600

# 初始化OpenAI客户端
client = OpenAI(api_key="sk-FYVJHiAuFkMwUb6RyurcBu4K9zAUS4l466WfMiapE1NpyDLC", base_url="https://api.moonshot.cn/v1")

# 确保用户数据目录存在
if not os.path.exists("user_data"):
    os.makedirs("user_data")

# 加载系统提示词
with open("认知疗法.txt", "r", encoding="utf-8") as file:
    system_prompt = file.read()

# 用户会话存储
user_sessions = {}


class CBTAgent:
    def __init__(self, user_id):
        self.user_id = user_id
        self.chat_history = []  # 聊天记录
        self.negative_thoughts = []  # 负性思维
        self.intervention_records = []  # 干预记录
        self.load_user_data()

    def load_user_data(self):
        """加载用户数据"""
        user_file = f"user_data/{self.user_id}.json"
        if os.path.exists(user_file):
            with open(user_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.chat_history = data.get("chat_history", [])
                self.negative_thoughts = data.get("negative_thoughts", [])
                self.intervention_records = data.get("intervention_records", [])

    def save_user_data(self):
        """保存用户数据"""
        user_file = f"user_data/{self.user_id}.json"
        data = {
            "chat_history": self.chat_history,
            "negative_thoughts": self.negative_thoughts,
            "intervention_records": self.intervention_records
        }
        with open(user_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


class DialogueModule:
    def __init__(self, agent):
        self.agent = agent
        self.current_stage = "information_gathering"  # 初始阶段为信息收集
        self.stages = ["information_gathering", "summary_feedback", "cognitive_restructuring", "intervention"]
        self.stage_index = 0

    def chat(self, user_input, max_retries=5):
        """与用户进行对话并识别负性思维"""
        # 初始化对话历史（如果为空）
        if not self.agent.chat_history:
            self.agent.chat_history.append({"role": "system", "content": system_prompt})

        # 添加用户输入到对话历史
        self.agent.chat_history.append({"role": "user", "content": user_input})

        # 根据当前阶段添加特定指令
        stage_instruction = self._get_stage_instruction()
        if stage_instruction:
            self.agent.chat_history.append({"role": "system", "content": stage_instruction})

        # 发起对话请求
        for attempt in range(max_retries):
            try:
                completion = client.chat.completions.create(
                    model="moonshot-v1-32k",
                    messages=self.agent.chat_history,
                    temperature=0.3,
                )
                response = completion.choices[0].message.content
                self.agent.chat_history.append({"role": "assistant", "content": response})

                # 识别负性思维
                # self._identify_negative_thoughts(user_input, response)

                # 检查是否需要进入下一阶段
                self._check_stage_transition(response)

                # 保存用户数据
                self.agent.save_user_data()

                return response
            except Exception as e:
                print(f"请求失败 (尝试 {attempt + 1}/{max_retries}): {str(e)}")
                if attempt < max_retries - 1:
                    print("5秒后重试...")
                    time.sleep(5)
                else:
                    print("达到最大重试次数。无法获取响应。")
                    return "无法生成回复，请稍后再试。"

    def _get_stage_instruction(self):
        """根据当前阶段获取特定指令"""
        instructions = {
            "information_gathering": "现在是信息收集阶段，请专注于收集用户的睡眠情况、日间功能、压力事件和自动思维。",
            "summary_feedback": "现在是总结反馈阶段，请总结用户的情况，并提供三维度归因和认知标记。",
            "cognitive_restructuring": "现在是认知重构阶段，请使用证据检验法、连续谱技术或行为实验设计帮助用户重构认知。",
            "intervention": "现在是综合干预阶段，请结合睡眠限制和刺激控制技术，提供个性化干预建议。"
        }
        return instructions.get(self.current_stage, "")

    def _check_stage_transition(self, response):
        """检查是否需要进入下一阶段"""
        # 检查回复中是否包含阶段转换的标志
        next_stage_markers = {
            "information_gathering": ["总结反馈阶段", "接下来我们进行总结反馈阶段"],
            "summary_feedback": ["认知重构阶段", "接下来我们进行认知重构阶段"],
            "cognitive_restructuring": ["综合干预阶段", "接下来我们进行综合干预阶段", "干预阶段"]
        }

        current_markers = next_stage_markers.get(self.current_stage, [])
        for marker in current_markers:
            if marker in response:
                self.stage_index += 1
                if self.stage_index < len(self.stages):
                    self.current_stage = self.stages[self.stage_index]
                    print(f"进入新阶段: {self.current_stage}")
                    break

    def _identify_negative_thoughts(self, user_input, response):
        """识别用户输入和AI回复中的负性思维"""
        # 构建提示词来识别负性思维
        prompt = f"""请分析以下对话中用户可能表现出的负性思维模式，并以JSON格式返回结果。
用户输入: {user_input}
AI回复: {response}

请识别:
1. 负性思维内容
2. 思维扭曲类型（如灾难化、非黑即白、过度概括等）
3. 严重程度（1-10）

仅返回JSON格式，不要有其他文字。如果没有识别到负性思维，返回空数组。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            result = completion.choices[0].message.content

            # 尝试解析JSON结果
            try:
                thoughts_data = json.loads(result)
                if thoughts_data and not isinstance(thoughts_data, list):
                    thoughts_data = [thoughts_data]

                # 添加时间戳
                for thought in thoughts_data:
                    if thought and isinstance(thought, dict):
                        thought["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        self.agent.negative_thoughts.append(thought)

            except json.JSONDecodeError:
                print("无法解析负性思维识别结果")
        except Exception as e:
            print(f"识别负性思维时出错: {str(e)}")


class ThoughtRecordModule:
    def __init__(self, agent):
        self.agent = agent

    def generate_thought_record(self):
        """生成负性思维记录表"""
        # 构建提示词来分析整个对话历史并识别负性思维
        conversation_history = "\n".join(
            [f"用户: {msg['content']}" if msg['role'] == 'user' else f"AI: {msg['content']}"
                for msg in self.agent.chat_history if msg['role'] in ['user', 'assistant']]
        )

        prompt = f"""请分析以下对话历史，识别用户可能表现出的负性思维模式，并以JSON格式返回结果。
对话历史:
{conversation_history}

请识别:
1. 负性思维内容
2. 思维扭曲类型（如灾难化、非黑即白、过度概括等）
3. 严重程度（1-10）

仅返回JSON格式，不要有其他文字。如果没有识别到负性思维，返回空数组。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            result = completion.choices[0].message.content

            # 尝试解析JSON结果
            try:
                thoughts_data = json.loads(result)
                if thoughts_data and not isinstance(thoughts_data, list):
                    thoughts_data = [thoughts_data]

                # 清空之前的负性思维记录
                self.agent.negative_thoughts = []

                # 添加新的负性思维记录（如果有）
                for thought in thoughts_data:
                    if thought and isinstance(thought, dict):
                        thought["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        self.agent.negative_thoughts.append(thought)

                # 保存用户数据
                self.agent.save_user_data()

                # 生成思维记录表
                if not thoughts_data:
                    return "尚未识别到负性思维记录。"

                thoughts_json = json.dumps(thoughts_data, ensure_ascii=False)
                table_prompt = f"""根据以下识别到的负性思维，生成一个结构化的负性思维记录表。
负性思维数据: {thoughts_json}

请包含以下内容:
1. 事件（触发负性思维的情境）
2. 自动思维（具体的负性想法）
3. 情绪反应（情绪类型和强度）
4. 思维扭曲类型
5. 替代性思维（更平衡、合理的想法）

以表格形式呈现结果。"""

                table_completion = client.chat.completions.create(
                    model="moonshot-v1-32k",
                    messages=[{"role": "user", "content": table_prompt}],
                    temperature=0.3,
                )
                return table_completion.choices[0].message.content

            except json.JSONDecodeError:
                print("无法解析负性思维识别结果")
                return "生成思维记录表时出错，请稍后再试。"
        except Exception as e:
            print(f"生成思维记录表时出错: {str(e)}")
            return "生成思维记录表时出错，请稍后再试。"


class CognitiveRestructuringModule:
    def __init__(self, agent):
        self.agent = agent

    def generate_restructuring_suggestions(self):
        """生成认知重构建议"""
        if not self.agent.negative_thoughts:
            return "尚未识别到需要重构的负性思维。"

        # 构建提示词来生成认知重构建议
        thoughts_json = json.dumps(self.agent.negative_thoughts[-3:], ensure_ascii=False)  # 只使用最近的3条记录
        prompt = f"""根据以下负性思维记录，生成个性化的认知重构建议。
负性思维数据: {thoughts_json}

请提供以下内容:
1. 针对每种思维扭曲类型的具体重构策略
2. 实用的认知挑战问题（如"有什么证据支持/反对这个想法？"）
3. 替代性思维的具体示例
4. 行为实验建议，帮助用户验证新的认知

请确保建议具体、实用且个性化。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            suggestions = completion.choices[0].message.content

            # 记录干预建议
            intervention_record = {
                "type": "cognitive_restructuring",
                "content": suggestions,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.agent.intervention_records.append(intervention_record)
            self.agent.save_user_data()

            return suggestions
        except Exception as e:
            print(f"生成认知重构建议时出错: {str(e)}")
            return "生成认知重构建议时出错，请稍后再试。"


class IntegratedInterventionModule:
    def __init__(self, agent):
        self.agent = agent

    def generate_sleep_restriction_plan(self):
        """生成睡眠限制计划"""
        # 从对话历史中提取睡眠相关信息
        sleep_info = self._extract_sleep_info()

        prompt = f"""根据以下用户的睡眠信息，生成个性化的睡眠限制计划。
睡眠信息: {sleep_info}

请提供以下内容:
1. 建议的就寝时间和起床时间
2. 每周睡眠时间调整计划
3. 实施计划的具体步骤
4. 可能遇到的困难和应对策略

请确保计划具体、实用且个性化。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            plan = completion.choices[0].message.content

            # 记录干预计划
            intervention_record = {
                "type": "sleep_restriction",
                "content": plan,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.agent.intervention_records.append(intervention_record)
            self.agent.save_user_data()

            return plan
        except Exception as e:
            print(f"生成睡眠限制计划时出错: {str(e)}")
            return "生成睡眠限制计划时出错，请稍后再试。"

    def generate_stimulus_control_plan(self):
        """生成刺激控制计划"""
        # 从对话历史中提取睡眠环境和习惯信息
        sleep_habits = self._extract_sleep_habits()

        prompt = f"""根据以下用户的睡眠习惯信息，生成个性化的刺激控制计划。
睡眠习惯: {sleep_habits}

请提供以下内容:
1. 卧室环境优化建议
2. 睡前放松活动推荐
3. 避免的刺激性活动清单
4. 建立睡眠仪式的具体步骤

请确保计划具体、实用且个性化。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            plan = completion.choices[0].message.content

            # 记录干预计划
            intervention_record = {
                "type": "stimulus_control",
                "content": plan,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.agent.intervention_records.append(intervention_record)
            self.agent.save_user_data()

            return plan
        except Exception as e:
            print(f"生成刺激控制计划时出错: {str(e)}")
            return "生成刺激控制计划时出错，请稍后再试。"

    def generate_integrated_intervention(self):
        """生成综合干预建议"""
        # 结合认知重构、睡眠限制和刺激控制生成综合干预
        cognitive_module = CognitiveRestructuringModule(self.agent)
        cognitive_suggestions = cognitive_module.generate_restructuring_suggestions()

        sleep_restriction = self.generate_sleep_restriction_plan()
        stimulus_control = self.generate_stimulus_control_plan()

        prompt = f"""根据以下三种干预方法，生成一个综合的、个性化的干预计划。

认知重构建议:
{cognitive_suggestions}

睡眠限制计划:
{sleep_restriction}

刺激控制计划:
{stimulus_control}

请提供一个整合这三种方法的综合干预计划，包括:
1. 每日实践步骤
2. 每周目标设定
3. 进展跟踪方法
4. 应对困难的策略

请确保计划具体、实用、个性化，并且易于执行。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            integrated_plan = completion.choices[0].message.content

            # 记录综合干预计划
            intervention_record = {
                "type": "integrated_intervention",
                "content": integrated_plan,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.agent.intervention_records.append(intervention_record)
            self.agent.save_user_data()

            return integrated_plan
        except Exception as e:
            print(f"生成综合干预计划时出错: {str(e)}")
            return "生成综合干预计划时出错，请稍后再试。"

    def _extract_sleep_info(self):
        """从对话历史中提取睡眠相关信息"""
        sleep_related_keywords = ["睡眠", "入睡", "醒来", "睡觉", "起床", "疲劳", "精力"]
        sleep_info = []

        for message in self.agent.chat_history:
            if message["role"] == "user":
                content = message["content"]
                if any(keyword in content for keyword in sleep_related_keywords):
                    sleep_info.append(content)

        return "\n".join(sleep_info) if sleep_info else "用户尚未提供详细的睡眠信息。"

    def _extract_sleep_habits(self):
        """从对话历史中提取睡眠习惯信息"""
        habit_related_keywords = ["习惯", "手机", "电视", "咖啡", "酒精", "运动", "放松", "环境", "噪音", "光线"]
        habits_info = []

        for message in self.agent.chat_history:
            if message["role"] == "user":
                content = message["content"]
                if any(keyword in content for keyword in habit_related_keywords):
                    habits_info.append(content)

        return "\n".join(habits_info) if habits_info else "用户尚未提供详细的睡眠习惯信息。"


class UserManagementModule:
    def __init__(self, agent):
        self.agent = agent

    def get_user_progress(self):
        """获取用户干预进展"""
        if not self.agent.intervention_records:
            return "尚未有干预记录。"

        # 构建提示词来生成进展报告
        records_json = json.dumps(self.agent.intervention_records, ensure_ascii=False)
        prompt = f"""根据以下干预记录，生成用户的进展报告。
干预记录: {records_json}

请提供以下内容:
1. 已实施的干预措施摘要
2. 干预效果评估
3. 进展趋势分析
4. 下一步干预建议

请以简洁明了的方式呈现报告。"""

        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-32k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            return completion.choices[0].message.content
        except Exception as e:
            print(f"生成进展报告时出错: {str(e)}")
            return "生成进展报告时出错，请稍后再试。"

    def save_intervention_result(self, result_type, content):
        """保存干预结果"""
        result_record = {
            "type": result_type,
            "content": content,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.agent.intervention_records.append(result_record)
        self.agent.save_user_data()
        return "干预结果已保存。"


# 获取或创建用户会话
def get_or_create_session(user_id=None):
    if not user_id:
        user_id = str(uuid.uuid4())  # 生成唯一ID

    if user_id not in user_sessions:
        # 创建新的会话
        agent = CBTAgent(user_id)
        user_sessions[user_id] = {
            "agent": agent,
            "dialogue_module": DialogueModule(agent),
            "thought_record_module": ThoughtRecordModule(agent),
            "cognitive_module": CognitiveRestructuringModule(agent),
            "intervention_module": IntegratedInterventionModule(agent),
            "user_management": UserManagementModule(agent),
            "is_first_message": True
        }

    return user_id, user_sessions[user_id]


# API路由
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_id = data.get('user_id')
    message = data.get('message')

    if not message:
        return jsonify({"error": "消息不能为空"}), 400

    # 获取或创建用户会话
    user_id, session_data = get_or_create_session(user_id)

    # 检查是否是首次消息
    if session_data["is_first_message"]:
        session_data["is_first_message"] = False
        welcome_message = "欢迎使用CBT-I治疗Agent系统！\n"
        welcome_message += "输入'exit'退出对话，输入'record'查看思维记录表，输入'restructure'获取认知重构建议，\n"
        welcome_message += "输入'sleep'获取睡眠限制计划，输入'stimulus'获取刺激控制计划，输入'integrated'获取综合干预计划，\n"
        welcome_message += "输入'progress'查看进展报告。"

        return jsonify({
            "user_id": user_id,
            "response": welcome_message
        })

    # 处理特殊指令
    if message.lower() == "exit":
        # 删除用户文件
        try:
            user_file = f"user_data/{user_id}.json"
            if os.path.exists(user_file):
                os.remove(user_file)
                print(f"已删除用户数据文件: {user_file}")
            else:
                print(f"用户数据文件不存在: {user_file}")
        except Exception as e:
            print(f"删除用户数据文件时出错: {str(e)}")

        # 删除会话数据
        if user_id in user_sessions:
            del user_sessions[user_id]

        # 重置会话状态
        session_data["is_first_message"] = True
        response = "感谢使用CBT-I治疗Agent系统，再见！"
    elif message.lower() == "record":
        response = session_data["thought_record_module"].generate_thought_record()
    elif message.lower() == "restructure":
        response = session_data["cognitive_module"].generate_restructuring_suggestions()
    elif message.lower() == "sleep":
        response = session_data["intervention_module"].generate_sleep_restriction_plan()
    elif message.lower() == "stimulus":
        response = session_data["intervention_module"].generate_stimulus_control_plan()
    elif message.lower() == "integrated":
        response = session_data["intervention_module"].generate_integrated_intervention()
    elif message.lower() == "progress":
        response = session_data["user_management"].get_user_progress()
    else:
        # 正常对话
        response = session_data["dialogue_module"].chat(message)

    return jsonify({
        "user_id": user_id,
        "response": response
    })


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5002, debug=True)
