from dotenv import load_dotenv
from src.trading import TradingBot
from src.content import ContentGenerator

def run():
    load_dotenv()
    print("OpenClaw 启动中...")
    
    # 初始化交易模块
    trading_bot = TradingBot()
    # 初始化内容生成模块
    content_gen = ContentGenerator()
    
    # 示例：运行交易策略
    trading_bot.run_strategy()
    # 示例：生成内容
    content = content_gen.generate_content("今日市场分析")
    print(content)

if __name__ == "__main__":
    run()
