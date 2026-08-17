---
id: pit-controller-confound
title: "Learning the Controller Instead of the Process"
type: pitfall
chapter: pitfalls
order: 2
summary: "In any controlled system, the strongest correlations are the control loop, and they invert when the setpoint changes."
confidence: established
sources: []
---

**The failure.** In a closed-loop system, the manipulated variable is a *function of* the controlled variable. A model trained on both learns the controller's transfer function, which is a real and strong relationship — and completely useless for predicting what the process will do under a different control policy.

**The canonical example.** Aeration blower power and dissolved oxygen in an activated sludge basin are tightly related, because the controller makes them so. A model learns "high blower power implies DO around setpoint". Change the setpoint and the relationship shifts. Put the plant in manual and it breaks entirely. The model never learned anything about oxygen transfer or biology.

**A good controller makes this worse, not better.** A well-tuned controller holds the controlled variable nearly constant and absorbs all the disturbance into the manipulated variable. So the controlled variable — the thing you were trying to predict — has almost no variance left to explain, and all the information about the actual disturbance has moved into the controller's effort. See [Toxic Shock](#cause-toxic-shock), where blower power is a better indicator than DO for exactly this reason.

### Recognising it

- Feature importance dominated by actuator variables — valve positions, blower speed, dosing rates, pump status.
- Very high R-squared on a controlled variable, which should always be suspicious: controlled variables are supposed to be boring.
- Performance that collapses when the operating regime changes.

### The fixes

1. **Model the disturbance, not the controlled variable.** Predict influent load, not basin DO. Load is exogenous; DO is regulated.
2. **Use the controller effort as the target or as the signal.** Oxygen supplied per unit load is a physically meaningful quantity that is not regulated to a setpoint.
3. **Include setpoints as features** so the model can at least condition on the policy rather than assuming it.
4. **Where possible, use data from periods of manual operation, setpoint changes, or commissioning tests.** These are the closest thing to interventional data you will get, and they are disproportionately informative — a few days of setpoint stepping can be worth months of closed-loop operation.
5. **State the intended use.** A model for anomaly detection under the current policy is legitimately allowed to encode the controller. A model intended to evaluate a *new* policy is not.
