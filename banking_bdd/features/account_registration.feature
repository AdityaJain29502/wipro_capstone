# features/account_registration.feature

Feature: New Customer Registration
  As a new customer
  I want to register on the banking portal
  So that I can access banking services

  Scenario: Register a new customer with valid details
    Given I am on the Parabank login page
    When I click on "Register" link
    And I fill in registration details:
      | Field          | Value       |
      | First Name     | Test        |
      | Last Name      | User        |
      | Address        | 123 Main St |
      | City           | New York    |
      | State          | NY          |
      | Zip Code       | 10001       |
      | Phone          | 1234567890  |
      | SSN            | 123-45-6789 |
      | Username       | testuser99  |
      | Password       | test@123    |
      | Confirm        | test@123    |
    And I submit the registration form
    Then I should see the welcome message for new account

  Scenario: Register with duplicate username
    Given I am on the Parabank login page
    When I click on "Register" link
    And I fill in registration details:
      | Field          | Value       |
      | First Name     | John        |
      | Last Name      | Smith       |
      | Address        | 456 Oak Ave |
      | City           | Boston      |
      | State          | MA          |
      | Zip Code       | 02101       |
      | Phone          | 9876543210  |
      | SSN            | 987-65-4321 |
      | Username       | john        |
      | Password       | demo        |
      | Confirm        | demo        |
    And I submit the registration form
    Then I should see a username already exists error
