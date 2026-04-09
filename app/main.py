from agent.release_agent import ReleaseAgent

if __name__ == "__main__":
    agent = ReleaseAgent()
    result = agent.run()
    print("\n🚀 RELEASE RESULT\n")
    print(result)