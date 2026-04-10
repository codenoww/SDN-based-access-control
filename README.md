# SDN-Based Access Control System using POX and Mininet

## 1. Introduction

This project demonstrates an SDN-based access control system using the POX controller and Mininet network emulator. The system enforces communication policies by allowing only authorized hosts to exchange packets while blocking all unauthorized traffic.

---

## 2. Objective

The objectives of this project are:

* To understand Software Defined Networking concepts
* To implement a centralized controller using POX
* To design and apply OpenFlow-based match–action rules
* To enforce access control using a whitelist policy

---

## 3. Tools and Technologies

* Mininet (Network Emulator)
* POX Controller
* OpenFlow Protocol
* Ubuntu (Virtual Machine)

---

## 4. Network Topology

The network consists of:

* One switch (s1)
* Three hosts:

  * h1: 10.0.0.1
  * h2: 10.0.0.2
  * h3: 10.0.0.3

All hosts are connected to a single switch.

---

## 5. Access Control Policy

| Source | Destination | Action  |
| ------ | ----------- | ------- |
| h1     | h2          | Allowed |
| h1     | h3          | Blocked |
| h2     | h3          | Blocked |

---

## 6. Implementation Details

* The switch sends unknown packets to the controller (PacketIn event).
* The controller extracts source and destination IP addresses.
* It checks the communication pair against a whitelist.
* If allowed, a flow rule is installed.
* If not, the packet is dropped.

---

## 7. Steps to Run

### Start Controller

```id="7lp9uz"
cd ~/pox
./pox.py ext.access_control
```

### Start Mininet

```id="d0ejdw"
sudo mn --topo single,3 --controller remote
```

---

## 8. Testing and Results

### 8.1 Allowed Communication

```id="s5vf9m"
h1 ping h2
```

Successful communication between authorized hosts.

<img width="1043" height="558" alt="controller" src="https://github.com/user-attachments/assets/923c89f5-5ab1-41ea-bfcc-6e3fe07b4b39" />


---

### 8.2 Blocked Communication

```id="53zz39"
h1 ping h3
```

Destination Host Unreachable.

<img width="545" height="217" alt="blocked" src="https://github.com/user-attachments/assets/1307c141-7541-4ac5-9b36-e47daa36c82f" />


---

### 8.3 Controller Output

Shows allowed and blocked traffic logs.

<img width="1411" height="922" alt="pingall" src="https://github.com/user-attachments/assets/9f586a42-ef6b-4fe4-93fb-7ed3400eafef" />


---

### 8.4 Mininet Topology

Network initialization and host creation.

<img width="1253" height="732" alt="error1" src="https://github.com/user-attachments/assets/e7e90dbd-af2a-402e-9009-1aa23c708955" />


---
### 8.5 Flow Table Entries

The flow table in the Open vSwitch switch shows the rules installed dynamically by the controller based on the access control policy.

Command used to view flow entries:

```
sudo ovs-ofctl dump-flows s1
```

These flow entries follow the match–action paradigm, where packets matching specific fields (such as source and destination IP) are either forwarded or dropped according to the controller's logic.

This confirms that the controller is successfully enforcing access control by installing appropriate flow rules in the switch.

<img width="1217" height="470" alt="Screenshot 2026-04-10 105250" src="https://github.com/user-attachments/assets/f6f7b801-5fa8-446b-8e8a-b01db31b8da9" />

8.6 Performance Testing using iperf

To evaluate the network performance, iperf was used to measure the bandwidth between hosts.

Command used:

Start server on h1:

h1 iperf -s

Run client on h2:

h2 iperf -c h1

The output shows the amount of data transferred and the bandwidth achieved between the hosts.

For allowed hosts (h1 and h2), the connection is successful and bandwidth is measured.

For blocked hosts (e.g., h3 to h1), the connection fails, demonstrating that access control policies are enforced.
<img width="1211" height="422" alt="Screenshot from 2026-04-10 14-29-58" src="https://github.com/user-attachments/assets/c97d8593-2484-4f51-97a7-d1d7235cc528" />



## 9. Observations

* Authorized hosts communicate successfully
* Unauthorized traffic is blocked
* Flow rules are dynamically installed

---

## 10. Conclusion

This project demonstrates how SDN enables centralized control and dynamic enforcement of network policies using a controller-based architecture.

---

## 11. Author<img width="1043" height="558" alt="controller" src="https://github.com/user-attachments/assets/dcf5b8f7-144f-47cb-b253-1eaf24a132f2" />


Anushka
