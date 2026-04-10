from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Whitelist
ALLOWED = [("10.0.0.1", "10.0.0.2")]

# MAC learning table
mac_to_port = {}

def _handle_PacketIn(event):
    packet = event.parsed
    in_port = event.port
    dpid = event.dpid

    if dpid not in mac_to_port:
        mac_to_port[dpid] = {}

    mac_to_port[dpid][packet.src] = in_port

    ip_packet = packet.find('ipv4')

    # If not IP, just flood
    if not ip_packet:
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)
        return

    src = str(ip_packet.srcip)
    dst = str(ip_packet.dstip)

    # 🔒 Access control check
    if (src, dst) not in ALLOWED and (dst, src) not in ALLOWED:
        log.info(f"Blocked: {src} -> {dst}")
        return

    log.info(f"Allowed: {src} -> {dst}")

    # Forward like a learning switch
    if packet.dst in mac_to_port[dpid]:
        out_port = mac_to_port[dpid][packet.dst]
    else:
        out_port = of.OFPP_FLOOD

    msg = of.ofp_flow_mod()
    msg.match = of.ofp_match.from_packet(packet, in_port)
    msg.actions.append(of.ofp_action_output(port=out_port))
    event.connection.send(msg)

def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
