from paper.paper import PaperTrader

bot = PaperTrader()

bot.buy(

    price=63000,

    quantity=0.01,

    stop_loss=62500,

    take_profit=64000

)

bot.sell(63500)

print(bot.stats())