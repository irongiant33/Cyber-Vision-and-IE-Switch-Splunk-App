# Reference Configurations for Enterprise/On-Premises Deployment

This directory contains reference configurations that illustrate how data sources are configured
for **Enterprise (on-premises) Splunk** deployments. These configurations are NOT included in
the main app package (which targets Splunk Cloud) but serve as implementation guidance.

## Files

- `inputs-enterprise-reference.conf` — Reference inputs.conf for Enterprise deployment
- `indexes-reference.conf` — Reference indexes.conf for index creation

## Important Note

The main `cisco_its_demo` app targets **Splunk Cloud**. All actual data ingestion on Cloud
is configured via the Splunk Cloud Data Manager or Admin UI — NOT via inputs.conf stanzas.
