# features/login.feature

Feature: Customer Authentication
  As a bank customer
  I want to log into my account securely
  So that I can manage my finances

  Background:
    Given I am on the Parabank login page

  Scenario: Successful login with valid credentials
    When I enter username "john" and password "demo"
    And I click the login button
    Then I should be redirected to the account overview page
    And I should see a welcome message

  Scenario: Failed login with invalid credentials
    When I enter username "wronguser" and password "wrongpass"
    And I click the login button
    Then I should see an error message "An internal error has occurred and has been logged."

  Scenario: Failed login with empty credentials
    When I enter username "" and password ""
    And I click the login button
    Then I should not be redirected to the account overview page

  Scenario Outline: Login with multiple invalid users
    When I enter username "<username>" and password "<password>"
    And I click the login button
    Then I should see an error message "An internal error has occurred and has been logged."

    Examples:
      | username    | password    |
      | fakeuser1   | wrongpass1  |
      | fakeuser2   | wrongpass2  |
