# QoS Priority Controller using SDN (Ryu + Mininet)

## 📌 Problem Statement
Implement a Simple QoS Priority Controller to:
- Identify traffic types
- Assign priority levels
- Install flow rules
- Measure latency impact

---

## 🧠 Basic Idea (Simple Understanding)

In a network:
- Some traffic is **important (ICMP / ping)** → should be fast
- Some traffic is **heavy (TCP / iperf)** → can wait

We use **SDN (Software Defined Networking)** to control this behavior.

👉 Controller (Ryu) decides priority  
👉 Switch follows rules  

---

## 🧰 Technologies Used
- Mininet (network simulation)
- Ryu Controller (SDN controller)
- OpenFlow 1.3 (protocol)
- Python

---

## 📂 Project Structure

```
qos-sdn-project/
│
├── controller/
│   └── qos_controller.py     # QoS logic (priority rules)
│
├── topology/
│   └── qos_topology.py       # Network design (hosts + switches)
│
├── cleanenv/                 # Python environment
├── screenshots/              # Project screenshots
└── README.md
```

---

## ⚙️ How to Run Project

### Step 1: Activate Environment

```bash
cd ~/qos-sdn-project
source cleanenv/bin/activate
```

---

### Step 2: Start Ryu Controller (Terminal 1)

```bash
python -m ryu.cmd.manager controller/qos_controller.py
```

👉 Expected:

```
QoS Controller Started
Switch connected!
```

### 📸 Controller Running
![Controller](screenshots/controller.png)

---

### Step 3: Start Mininet Topology (Terminal 2)

```bash
cd ~/qos-sdn-project
sudo python3 topology/qos_topology.py
```

👉 Expected:

```
Testing connectivity...
0% dropped (12/12 received)
```

### 📸 Topology Running
![Topology](screenshots/topology.png)

---

## 🧪 Testing QoS

### ✅ Test 1: Normal Ping (No Load)

```bash
h1 ping h2 -c 10
```

### 📸 Normal Ping Result
![Ping Normal](screenshots/ping-normal.png)

---

### ✅ Test 2: Create TCP Traffic (Background Load)

```bash
h4 iperf -s &
h3 iperf -c 10.0.0.4 &
```

---

### ✅ Test 3: Ping During Load

```bash
h1 ping h2 -c 10
```

### 📸 Ping with TCP Load
![Ping Load](screenshots/ping-load.png)

---

## 🔍 Check Flow Rules

```bash
sh ovs-ofctl -O OpenFlow13 dump-flows s1
```

👉 Expected Output:
- ICMP → `priority=100`
- Others → `priority=1`

### 📸 Flow Rules
![Flows](screenshots/flows.png)

---

## 📊 Observations

| Scenario              | Latency         |
| --------------------- | --------------- |
| Normal Ping           | Low             |
| With TCP Load         | Slight increase |
| ICMP Priority Applied | Still stable    |

---

## 🧠 What is Happening?

ICMP packets are matched using:
```
ip_proto = 1
```

Controller installs:
- **High priority rule** → ICMP (priority = 100)
- **Low priority rule** → Others (priority = 1)

Switch follows these rules automatically via OpenFlow 1.3.

---

## 🎯 Conclusion

This project demonstrates:
- How SDN controls traffic dynamically
- How priority improves network performance
- How real-time network decisions are made by a centralized controller

---

## ⚠️ Note on Implementation

This implementation demonstrates **priority using flow rules** (not queue-based bandwidth QoS).  
Queue-based QoS can be extended using OVS QoS features if needed.

---
