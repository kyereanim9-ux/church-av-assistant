import sys, json, asyncio, certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts
voice, pitch, rate, text, out, js = sys.argv[1:7]
async def main():
    c = edge_tts.Communicate(text, voice, pitch=pitch, rate=rate, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": words.append([ch["text"], ch["offset"] / 1e7])
    json.dump(words, open(js, "w"), ensure_ascii=False)
asyncio.run(main())
