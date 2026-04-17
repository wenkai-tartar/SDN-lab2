from frrnet import frrnet_main
from frrnet.topo import FrrTopo


class FatTreeTopo(FrrTopo):
    def build(self):
        k = 4
        half_k = k // 2

        if k != 4:
            raise ValueError("This lab topology is fixed to k=4.")

        cores = {}

        for core_idx in range(1, half_k * half_k + 1):
            core_name = f"c{core_idx}"
            cores[core_idx] = self.addSwitch(core_name, daemons=["bgpd"])

        for pod in range(1, k + 1):
            aggs = {}
            edges = {}

            for agg_idx in range(1, half_k + 1):
                agg_name = f"a{pod}{agg_idx}"
                aggs[agg_idx] = self.addSwitch(agg_name, daemons=["bgpd"])

            for edge_idx in range(1, half_k + 1):
                edge_name = f"e{pod}{edge_idx}"
                edge = self.addSwitch(edge_name, daemons=["bgpd"])
                edges[edge_idx] = edge

                for host_idx in range(1, half_k + 1):
                    host_name = f"h{pod}{edge_idx}{host_idx}"
                    subnet_id = pod * 10 + (edge_idx - 1) * half_k + host_idx
                    subnet = f"192.168.{subnet_id}"
                    host_ip = f"{subnet}.2/24"
                    gateway = f"via {subnet}.1"
                    host = self.addHost(host_name, ip=host_ip, defaultRoute=gateway)
                    self.addLink(host, edge, intf2=f"Ethernet1-{host_idx + 2}")

            for edge_idx, edge in edges.items():
                for agg_idx, agg in aggs.items():
                    self.addLink(
                        edge,
                        agg,
                        intf1=f"Ethernet1-{agg_idx}",
                        intf2=f"Ethernet1-{edge_idx}",
                        bw=10,
                        delay="10ms",
                    )

            for agg_idx, agg in aggs.items():
                core_offset = (agg_idx - 1) * half_k
                for uplink_idx in range(1, half_k + 1):
                    core_idx = core_offset + uplink_idx
                    self.addLink(
                        agg,
                        cores[core_idx],
                        intf1=f"Ethernet1-{half_k + uplink_idx}",
                        intf2=f"Ethernet1-{pod}",
                        bw=10,
                        delay="10ms",
                    )


if __name__ == "__main__":
    frrnet_main(FatTreeTopo)
