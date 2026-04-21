Feature: Login Page
  Scenario Outline: User Login Successfully
    Given User have the username as "<username>" and password as "<password>"
    When User logs clicks on the login button
    Then User should see "<result>"
    Examples:
    | username | password | result |
    | standard_user | secret_sauce | success |
#    | standard_users | secret_sauce | error  |
#    |                |              | error  |
#    | standard_user  |              | error  |
#    | locked_out_user | secret_sauce | error |
