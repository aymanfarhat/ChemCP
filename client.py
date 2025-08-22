import asyncio
from fastmcp import Client

client = Client("server.py")

async def get_fingerprint():
    async with client:
        result = await client.call_tool("get_fingerprint", {"smiles": "c1ccccc1"})
        print(result)

async def get_similarity():
    async with client:
        result = await client.call_tool("get_tanimoto_similarity", {"smiles1": "c1ccccc1OC", "smiles2": "c1ccccc1O"})
        print(result)

async def get_similarity_matrix():
    async with client:
        result = await client.call_tool("get_similarity_matrix", {"smiles_list": ["c1ccccc1OC", "c1ccccc1O", "c1ccccc1"]})
        print(result)

async def get_molecular_properties():
    async with client:
        result = await client.call_tool("get_molecular_properties", {"smiles": "c1ccccc1OC"})
        print(result)

async def get_sdf():
    async with client:
        result = await client.call_tool("get_sdf", {"smiles": "c1ccccc1OC"})
        print(result)

asyncio.run(get_sdf())
#asyncio.run(get_molecular_properties())
#asyncio.run(get_fingerprint())
#asyncio.run(get_similarity())
#asyncio.run(get_similarity_matrix())