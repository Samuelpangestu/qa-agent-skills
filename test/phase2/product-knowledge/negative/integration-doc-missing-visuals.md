# Integration: Jira API

**Status:** Draft
**Owner:** QA Platform Team
**Last Updated:** 2026-12-13

## Overview

Integration with Jira for issue tracking and test result reporting.

## Protocol and Format

- Protocol: REST API
- Data Format: JSON
- Authentication: Bearer token

## Endpoints

### Get Issue

**Method:** GET
**URL:** `/rest/api/3/issue/{issueId}`
**Description:** Retrieve issue details

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 401 | Unauthorized | Invalid token |
