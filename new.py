import asyncio, asyncpg
async def check(): 
  conn = await asyncpg.connect(user='sonny', password='trustno2$', database='sync', host='23.128.116.14')
  print(await conn.fetchval('SELECT version();'))
  await conn.close()
asyncio.run(check())

