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

(Add screenshot here)

---

### 8.2 Blocked Communication

```id="53zz39"
h1 ping h3
```

Destination Host Unreachable.

(Add screenshot here)

---

### 8.3 Controller Output

Shows allowed and blocked traffic logs.

(Add screenshot here)

---

### 8.4 Mininet Topology

Network initialization and host creation.

(Add screenshot here)

---

### 8.5 Pingall Result

Shows partial connectivity due to access control.

(Add screenshot here)

---

## 9. Observations

* Authorized hosts communicate successfully
* Unauthorized traffic is blocked
* Flow rules are dynamically installed

---

## 10. Conclusion

This project demonstrates how SDN enables centralized control and dynamic enforcement of network policies using a controller-based architecture.

---

## 11. Author

Anushka
