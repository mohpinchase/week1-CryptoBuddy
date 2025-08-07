import random
import time
from datetime import datetime

class CryptoBuddy:
    def __init__(self):
        self.name = "CryptoBuddy"
        self.greeting_messages = [
            "🚀 Hey there! I'm CryptoBuddy, your crypto sidekick!",
            "🌟 Welcome to the crypto universe! I'm here to help!",
            "💰 Ready to explore some digital gold? Let's dive in!"
        ]
        
        # Extended cryptocurrency database with more realistic data
        self.crypto_db = {
            "Bitcoin": {
                "symbol": "BTC",
                "price_trend": "rising",
                "market_cap": "high",
                "energy_use": "high",
                "sustainability_score": 3,
                "risk_level": "medium",
                "description": "The original cryptocurrency and digital gold standard"
            },
            "Ethereum": {
                "symbol": "ETH", 
                "price_trend": "stable",
                "market_cap": "high",
                "energy_use": "medium",
                "sustainability_score": 6,
                "risk_level": "medium",
                "description": "Smart contract platform powering DeFi and NFTs"
            },
            "Cardano": {
                "symbol": "ADA",
                "price_trend": "rising",
                "market_cap": "medium",
                "energy_use": "low",
                "sustainability_score": 8,
                "risk_level": "medium",
                "description": "Academic blockchain focused on sustainability and research"
            },
            "Solana": {
                "symbol": "SOL",
                "price_trend": "volatile",
                "market_cap": "medium",
                "energy_use": "low",
                "sustainability_score": 7,
                "risk_level": "high",
                "description": "High-speed blockchain for DApps and crypto projects"
            },
            "Polygon": {
                "symbol": "MATIC",
                "price_trend": "rising",
                "market_cap": "medium",
                "energy_use": "very_low",
                "sustainability_score": 9,
                "risk_level": "medium",
                "description": "Ethereum scaling solution with eco-friendly approach"
            }
        }
        
        # Chatbot personality responses
        self.responses = {
            "confused": [
                "🤔 Hmm, I didn't quite catch that. Try asking about 'sustainable coins' or 'profitable crypto'!",
                "💭 Not sure what you mean! Ask me about trends, sustainability, or specific coins!",
                "🤷‍♀️ Let me know if you want advice on profitability, sustainability, or market trends!"
            ],
            "goodbye": [
                "🌟 Happy investing! Remember - only invest what you can afford to lose!",
                "🚀 May your portfolio be green and your gains be real! See you later!",
                "💎 Keep those diamond hands strong! Catch you on the flip side!"
            ]
        }

    def display_welcome(self):
        """Display welcome message and available commands"""
        print("=" * 60)
        print(f"    🤖 {self.name} - Your Crypto Investment Advisor")
        print("=" * 60)
        print(random.choice(self.greeting_messages))
        print("\n📋 What I can help you with:")
        print("   • Find sustainable/eco-friendly cryptocurrencies")
        print("   • Identify profitable/trending coins")
        print("   • Get specific coin information")
        print("   • Compare different cryptocurrencies")
        print("   • General crypto market advice")
        print("\n💬 Try asking:")
        print("   - 'What's the most sustainable crypto?'")
        print("   - 'Which coins are trending up?'")
        print("   - 'Tell me about Bitcoin'")
        print("   - 'Compare Ethereum and Cardano'")
        print("\n⚠️  DISCLAIMER: This is for educational purposes only.")
        print("    Cryptocurrency investments are risky. Always DYOR!")
        print("=" * 60)

    def get_sustainable_recommendations(self):
        """Find most sustainable cryptocurrencies"""
        sustainable_coins = []
        for coin, data in self.crypto_db.items():
            if data["sustainability_score"] >= 7:
                sustainable_coins.append((coin, data))
        
        if sustainable_coins:
            # Sort by sustainability score
            sustainable_coins.sort(key=lambda x: x[1]["sustainability_score"], reverse=True)
            top_coin = sustainable_coins[0]
            
            response = f"🌱 For sustainability, I recommend **{top_coin[0]} ({top_coin[1]['symbol']})**!\n"
            response += f"   • Sustainability Score: {top_coin[1]['sustainability_score']}/10\n"
            response += f"   • Energy Use: {top_coin[1]['energy_use'].replace('_', ' ').title()}\n"
            response += f"   • Why: {top_coin[1]['description']}\n"
            
            if len(sustainable_coins) > 1:
                response += f"\n🌿 Other eco-friendly options:\n"
                for coin, data in sustainable_coins[1:3]:  # Show top 3
                    response += f"   • {coin} ({data['symbol']}) - Score: {data['sustainability_score']}/10\n"
                    
            return response
        else:
            return "🤔 No highly sustainable options found in my database."

    def get_profitable_recommendations(self):
        """Find most profitable/trending cryptocurrencies"""
        profitable_coins = []
        for coin, data in self.crypto_db.items():
            if data["price_trend"] == "rising" and data["market_cap"] in ["high", "medium"]:
                profitable_coins.append((coin, data))
        
        if profitable_coins:
            # Sort by market cap and trend
            profitable_coins.sort(key=lambda x: (x[1]["market_cap"] == "high", x[1]["price_trend"] == "rising"), reverse=True)
            top_coin = profitable_coins[0]
            
            response = f"📈 For profitability, consider **{top_coin[0]} ({top_coin[1]['symbol']})**!\n"
            response += f"   • Price Trend: {top_coin[1]['price_trend'].title()} 🚀\n"
            response += f"   • Market Cap: {top_coin[1]['market_cap'].title()}\n"
            response += f"   • Risk Level: {top_coin[1]['risk_level'].title()}\n"
            response += f"   • About: {top_coin[1]['description']}\n"
            
            if len(profitable_coins) > 1:
                response += f"\n💰 Other trending options:\n"
                for coin, data in profitable_coins[1:3]:
                    response += f"   • {coin} ({data['symbol']}) - {data['price_trend'].title()} trend\n"
                    
            return response
        else:
            return "🤔 No strongly trending coins found right now."

    def get_coin_info(self, coin_name):
        """Get detailed information about a specific coin"""
        coin_name = coin_name.title()
        if coin_name in self.crypto_db:
            data = self.crypto_db[coin_name]
            response = f"📊 **{coin_name} ({data['symbol']}) Analysis**\n"
            response += f"   • Price Trend: {data['price_trend'].title()}\n"
            response += f"   • Market Cap: {data['market_cap'].title()}\n"
            response += f"   • Energy Use: {data['energy_use'].replace('_', ' ').title()}\n"
            response += f"   • Sustainability Score: {data['sustainability_score']}/10\n"
            response += f"   • Risk Level: {data['risk_level'].title()}\n"
            response += f"   • Description: {data['description']}\n"
            
            # Add investment advice
            if data["sustainability_score"] >= 7 and data["price_trend"] == "rising":
                response += "\n✨ **CryptoBuddy's Take**: Great combo of growth potential and eco-friendliness!"
            elif data["sustainability_score"] >= 7:
                response += "\n🌱 **CryptoBuddy's Take**: Excellent for long-term sustainable investing!"
            elif data["price_trend"] == "rising":
                response += "\n📈 **CryptoBuddy's Take**: Good short-term profit potential!"
            else:
                response += "\n⚖️ **CryptoBuddy's Take**: Consider your investment goals carefully."
                
            return response
        else:
            available_coins = ", ".join(self.crypto_db.keys())
            return f"🤔 I don't have data on {coin_name}. I know about: {available_coins}"

    def compare_coins(self, user_input):
        """Compare multiple cryptocurrencies"""
        # Simple comparison logic - look for coin names in the input
        found_coins = []
        for coin in self.crypto_db.keys():
            if coin.lower() in user_input.lower():
                found_coins.append(coin)
        
        if len(found_coins) >= 2:
            response = "⚖️ **Comparison Results**\n\n"
            for coin in found_coins[:3]:  # Compare max 3 coins
                data = self.crypto_db[coin]
                response += f"**{coin} ({data['symbol']})**\n"
                response += f"  📈 Trend: {data['price_trend'].title()}\n"
                response += f"  🌱 Sustainability: {data['sustainability_score']}/10\n"
                response += f"  ⚡ Energy: {data['energy_use'].replace('_', ' ').title()}\n"
                response += f"  📊 Market Cap: {data['market_cap'].title()}\n\n"
            
            # Provide recommendation
            best_sustainable = max(found_coins, key=lambda x: self.crypto_db[x]["sustainability_score"])
            best_profit = None
            for coin in found_coins:
                if self.crypto_db[coin]["price_trend"] == "rising":
                    best_profit = coin
                    break
            
            response += "🎯 **My Recommendation**:\n"
            if best_profit:
                response += f"   • For profits: {best_profit}\n"
            response += f"   • For sustainability: {best_sustainable}\n"
            
            return response
        else:
            return "🤔 Please mention at least 2 cryptocurrencies for comparison!"

    def analyze_user_input(self, user_input):
        """Main logic to analyze user input and provide appropriate response"""
        user_input = user_input.lower().strip()
        
        # Exit conditions
        if any(word in user_input for word in ["bye", "exit", "quit", "goodbye", "see you"]):
            return random.choice(self.responses["goodbye"])
        
        # Sustainability queries
        if any(word in user_input for word in ["sustainable", "eco", "green", "environment", "energy"]):
            return self.get_sustainable_recommendations()
        
        # Profitability queries  
        if any(word in user_input for word in ["profitable", "profit", "trending", "rising", "bull", "moon", "gains"]):
            return self.get_profitable_recommendations()
        
        # Specific coin information
        for coin in self.crypto_db.keys():
            if coin.lower() in user_input and not any(comp_word in user_input for comp_word in ["compare", "vs", "versus"]):
                return self.get_coin_info(coin)
        
        # Comparison queries
        if any(word in user_input for word in ["compare", "vs", "versus", "difference", "better"]):
            return self.compare_coins(user_input)
        
        # General advice
        if any(word in user_input for word in ["advice", "recommend", "suggest", "should", "best"]):
            return ("💡 **General Crypto Advice**\n"
                   "• Diversify your portfolio across different coins\n"
                   "• Consider both profitability AND sustainability\n"
                   "• Never invest more than you can afford to lose\n"
                   "• DYOR (Do Your Own Research) always!\n"
                   "• For specific recommendations, ask about 'sustainable' or 'profitable' coins!")
        
        # Help queries
        if any(word in user_input for word in ["help", "what can", "commands", "options"]):
            return ("🆘 **How to use CryptoBuddy**\n"
                   "• Ask about sustainable coins: 'What's eco-friendly?'\n"
                   "• Find profitable options: 'Which coins are trending?'\n"
                   "• Get coin details: 'Tell me about Bitcoin'\n"
                   "• Compare coins: 'Compare Ethereum vs Cardano'\n"
                   "• General advice: 'What should I invest in?'")
        
        # Default confused response
        return random.choice(self.responses["confused"])

    def chat_loop(self):
        """Main chatbot conversation loop"""
        self.display_welcome()
        
        print(f"\n💬 Start chatting with {self.name}! (Type 'bye' to exit)\n")
        
        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                if not user_input:
                    print("CryptoBuddy: 🤔 Say something! I'm here to help!")
                    continue
                
                # Add typing effect for more realistic conversation
                print("CryptoBuddy: ", end="", flush=True)
                time.sleep(0.5)  # Brief pause for realism
                
                # Get and display response
                response = self.analyze_user_input(user_input)
                print(response)
                
                # Check if user wants to exit
                if any(word in user_input.lower() for word in ["bye", "exit", "quit", "goodbye"]):
                    break
                    
                print()  # Add spacing between conversations
                
            except KeyboardInterrupt:
                print(f"\n\nCryptoBuddy: 👋 Interrupted! {random.choice(self.responses['goodbye'])}")
                break
            except Exception as e:
                print(f"CryptoBuddy: 😅 Oops! Something went wrong: {e}")
                print("Let's try again!")

def main():
    """Main function to run the chatbot"""
    try:
        crypto_bot = CryptoBuddy()
        crypto_bot.chat_loop()
    except Exception as e:
        print(f"Error starting CryptoBuddy: {e}")
        print("Please check your Python environment and try again.")

if __name__ == "__main__":
    # ASCII Art Banner
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║                    🚀 CRYPTOBUDDY 🚀                     ║
    ║            Your AI-Powered Crypto Advisor                ║
    ║                                                          ║
    ║              Week 1 - PLP Academy Project                ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    main()