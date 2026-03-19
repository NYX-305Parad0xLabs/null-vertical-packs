# Dealership Operations Pack

## Use Case Overview

- route inbound leads to the right salesperson or BDC queue
- automate appointment reminders and no-show follow-up
- monitor aging inventory and financing packet readiness
- give dealership management a controlled automation layer without losing approvals on sensitive customer actions

## Trigger / Action Map

| Trigger | Condition | Action | Output |
|---|---|---|---|
| new internet lead | source tagged as high intent | assign to rep and send intro template | lead assignment record |
| appointment tomorrow | customer unconfirmed | send reminder and log response | appointment confirmation status |
| no-show recorded | no follow-up sent | create recovery sequence draft | no-show recovery task |
| finance packet incomplete | deal marked pending finance | request missing documents | finance readiness alert |

## Required Integrations

- dealership CRM
- dealer DMS
- SMS platform
- email
- calendar

## Approval Policy Suggestions

- auto-approve reminders and internal alerts
- require manager approval for pricing changes and finance-sensitive outbound communication
- require finance approval before requesting additional funding documents outside standard packet

## Monetization Strategy

- packaged as rooftop ops automation
- higher-tier offer for multi-location reporting
- services revenue from CRM/DMS mapping and template setup

## Sample Dashboards

- lead response SLA board
- upcoming appointments and confirmation gaps
- inventory aging alerts
- pending finance packet tracker

## Success Metrics

- median lead response under 10 minutes
- show rate lift by location
- reduced no-show recovery lag
- finance packet completion before F&I handoff
