# Monitoring, incidents and switching off

**Why it matters:** a system that was good at launch can be harmful a year later. PECB has a whole domain on this.

## Why performance falls
- **Data drift**: the inputs change
- **Concept drift**: the relationship between input and result changes, for example after a crisis
- **Function creep**: people use the system for something else
- **Vendor updates**: the model underneath changes

You only notice if you set a **baseline, metrics and thresholds** before the launch.

## What to monitor
Error rates **by group**, drift, incidents, complaints, and **how often people override the system**. 100% agreement over months isn't a good sign, but possible **automation bias**. Test it with samples and planted cases.

## When something happens
1. **Contain**: stop, or switch to a manual process
2. **Secure evidence**: never delete logs
3. **Analyse** the cause
4. **Inform**: those affected, provider, authorities, within the deadline
5. **Correct and learn**

A communication plan (who, whom, when, what) exists **beforehand**.

## Provider and deployer share the work
The provider runs **post-market monitoring** based on a plan (Article 72), which is part of the technical documentation. The deployer monitors operation and reports back.

## Reassess
At fixed intervals, **and** with a new purpose, new users, an update, an incident or a new law.

## The end of the lifecycle
Every system needs a **deactivation plan**: who may stop it, by which criteria, and what runs instead? On final shutdown: keep documents as long as required, delete personal data on time, support users. NIST names it as Govern 1.7.

## Exam traps
- Containing comes before retraining.
- Complaints are a late signal, not a monitoring system.
- Switching off doesn't end retention duties.

## Recap
- Baseline before launch, thresholds with named people.
- Contain, secure, analyse, inform, improve.
- Plan the end from the start.
