import asyncio
import sys
import os

# Fix Windows console encoding cho tiếng Việt
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

# Cấu hình PYTHONPATH
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, PROJECT_ROOT)

from dotenv import load_dotenv
load_dotenv(os.path.join(PROJECT_ROOT, '.env'))

from src.engine.npc_agent import NPCAgent

async def main():
    print("=== DEMO AI CO-WORKER ENGINE ===")
    print("1. Gucci Group CEO (Alessandro)")
    print("2. Gucci Group CHRO (Beatrice)")
    print("3. Regional Manager EMEA (Carlo)")
    
    choice = input("Chọn nhân vật để tương tác (1/2/3): ")
    
    persona_map = {
        "1": "gucci_ceo",
        "2": "gucci_chro",
        "3": "gucci_regional_mgr"
    }
    
    persona_id = persona_map.get(choice, "gucci_ceo")
    session_id = "demo_session_001"
    
    try:
        agent = NPCAgent(persona_id=persona_id, session_id=session_id)
        print(f"\nĐã kết nối với {agent.persona.role} ({agent.persona.name}).")
        print("Nhập 'quit' để thoát.\n")
        
        while True:
            user_msg = input("Bạn: ")
            if user_msg.lower() == 'quit':
                break
                
            print("Đang suy nghĩ...")
            response = await agent.respond(user_msg)
            
            print(f"\n{agent.persona.name}: {response['assistant_message']}")
            print(f"[State Update: {response['state_update']['emotional_scores']}]\n")
            
    except Exception as e:
        print(f"Lỗi: {e}. Vui lòng kiểm tra GOOGLE_API_KEY trong file .env")

if __name__ == "__main__":
    asyncio.run(main())
