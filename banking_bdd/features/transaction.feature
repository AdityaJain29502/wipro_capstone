# features/transaction.feature

Feature: Transaction History Verification
  As a bank customer
  I want to view my transaction history
  So that I can verify all my financial activities

  Background:
    Given I am logged in as "john" with password "demo"

  Scenario: View transaction history for an account
    Given I navigate to the accounts overview page
    When I click on an account to view details
    Then I should see the account activity page
    And transaction records should be displayed

  Scenario: Verify transaction after fund transfer
    Given I navigate to the Transfer Funds page
    When I enter transfer amount "75"
    And I select source and destination accounts
    And I click the Transfer button
    Then the transfer should be successful
    Given I navigate to the accounts overview page
    When I click on an account to view details
    Then I should see the account activity page

  Scenario: Search transactions by date range
    Given I navigate to the accounts overview page
    When I click on an account to view details
    And I filter transactions by activity type "All"
    Then transaction records should be displayed
