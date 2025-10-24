from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent

app = BedrockAgentCoreApp()

# AIエージェントの作成
agent = Agent(
    ## システムプロンプト設定
    system_prompt="日本語で回答してください。"
)

@app.entrypoint
def invoke(payload):
    # ユーザープロンプトの取得
    user_message = payload.get("prompt", "こんにちは。元気ですか？")
    # ユーザプロンプトをもとに回答を生成して返却
    result = agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()