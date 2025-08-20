from sanic import Sanic
from sanic.response import text

app = Sanic(__name__)

@app.get("/")
async def index(request):
    return text("DSI_IDL2 - IC - 2025")

if __name__ == "__main__":
    app.run(debug=True, port=4000)