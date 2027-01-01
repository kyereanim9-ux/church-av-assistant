import certifi,asyncio; certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts
J=[('v1',"Ce soir-là, aucun des deux ne voulait faire le premier pas."),('v2',"Alors Daniel s'est levé."),('v3',"Il a juste tendu la main."),('v4',"Parfois, l'amour recommence comme ça.")]
async def go():
    for i,t in J:
        for k in range(3):
            try: await edge_tts.Communicate(t,'fr-CH-FabriceNeural',rate='-9%',pitch='-2Hz').save(f'{i}.mp3'); print(i,'ok'); break
            except Exception as e: print(i,type(e).__name__); await asyncio.sleep(6)
asyncio.run(go())
