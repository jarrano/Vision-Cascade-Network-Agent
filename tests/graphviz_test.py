from graphviz import Digraph

# 1. Create a directed graph object
# comment parameter is just a comment in the generated dot file and doesn't affect the drawing
dot = Digraph(name='network_topology', comment='Simple Network Topology', format='png')

# 2. Set global graph attributes (optional)
# rankdir='TB' means Top to Bottom, which is very suitable for network hierarchies
# For left-to-right (horizontal), you can change it to 'LR'
dot.attr(rankdir='TB', size='8,8')

# 3. Define nodes (devices)
# name is the internal ID, label is the displayed text, shape controls the shape
dot.node('CoreSW', 'Core Switch\n(Cisco 9500)', shape='box', style='filled', fillcolor='lightblue')
dot.node('AccSW1', 'Access Switch 1\n(Floor 1)', shape='box')
dot.node('AccSW2', 'Access Switch 2\n(Floor 2)', shape='box')
dot.node('Server', 'App Server\n10.0.0.10', shape='cylinder', style='filled', fillcolor='lightgrey')
dot.node('PC1', 'Dev PC\n10.0.1.5', shape='ellipse')
dot.node('PC2', 'Test PC\n10.0.2.5', shape='ellipse')

# 4. Define edges (connections)
# Core switch connects to two access switches
dot.edge('CoreSW', 'AccSW1', label='10G Fibre')
dot.edge('CoreSW', 'AccSW2', label='10G Fibre')

# Access switches connect to terminal devices
dot.edge('AccSW1', 'PC1')
dot.edge('AccSW2', 'PC2')

# Server connects directly to the core switch, using a dashed line to represent a backup or special link
dot.edge('CoreSW', 'Server', style='dashed', label='1G Copper')

# 5. Render and save as .png
# render method will automatically call the system's dot program to generate the image
# view=True will automatically open the image after generation (convenient for debugging in PyCharm)
# cleanup=True will delete the intermediate .dot source file, keeping the directory clean
output_path = dot.render(filename='my_network_diagram', view=True, cleanup=True)

print(f"The diagram has been generated: {output_path}")