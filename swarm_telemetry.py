import asyncio, time

class NeuralGridNode:
    def __init__(self, node_id: str):
        self.node_id = node_id

    async def pulse(self) -> dict:
        await asyncio.sleep(0.01)
        return {'node': self.node_id, 'status': 'ONLINE', 'ts': time.time()}

if __name__ == '__main__':
    print(asyncio.run(NeuralGridNode('EDGE-01').pulse()))
