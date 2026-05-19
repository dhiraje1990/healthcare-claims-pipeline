Feature: High-Value Claim Alerting

  Scenario: A claim over 50000 is processed
    Given a healthcare claim with amount 60000
    When the system processes the claim
    Then an alert message should be generated for the adjuster