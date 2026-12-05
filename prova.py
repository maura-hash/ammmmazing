from mazegen import MazeGenerator

gen = MazeGenerator(20, 15, (0, 0), (19, 14), perfect=True, seed=42)
maze = gen.generate()
print(maze)