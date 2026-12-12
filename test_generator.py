# Step 3: Create the Test Script
# Create a new file called test_generator.py. This script mocks what the Agent does.
# It creates fake data mimicking what the Vision Model would return, and tests the generator.

from models import NetworkIR, Device, Link
from diagram_generator import generate_network_diagram


def test_tool_3_generation():
    print("--- STARTING TEST FOR TOOL 3 ---")

    # 1. MOCK IR (Simulating Tool 2's output after Agent processing)
    mock_ir = NetworkIR(
        title="Test Network Topology",
        devices=[
            Device(id="Core", label="Core Switch\n(Cisco 9500)", vendor="Cisco", shape="box", color="lightblue"),
            Device(id="Acc1", label="Access SW 1", vendor="Cisco", shape="box", color="lightgrey"),
            Device(id="Acc2", label="Access SW 2", vendor="Cisco", shape="box", color="lightgrey"),
            Device(id="Server", label="App Server\n10.0.0.10", shape="cylinder", color="orange"),
            Device(id="PC1", label="Dev PC\n10.0.1.5", shape="ellipse", color="white")
        ],
        links=[
            Link(source="Core", target="Acc1", label="10G Fibre"),
            Link(source="Core", target="Acc2", label="10G Fibre"),
            Link(source="Acc1", target="PC1", label="1G"),
            Link(source="Core", target="Server", label="1G Backup", style="dashed")
        ]
    )

    print(f"Mock IR created with {len(mock_ir.devices)} devices and {len(mock_ir.links)} links.")

    # 2. RUN TOOL 3
    print("Calling Tool 3 (Graphviz Generator)...")
    try:
        output_path = generate_network_diagram(mock_ir, output_name="test_network_diagram")
        print(f"✅ SUCCESS! Diagram generated at: {output_path}")

        # Optional: Print the raw DOT code for debugging
        # dot = graphviz.Digraph()
        # print(dot.source)

    except Exception as e:
        print(f"❌ FAILED. Error: {e}")


if __name__ == "__main__":
    test_tool_3_generation()