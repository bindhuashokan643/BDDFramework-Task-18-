Feature: Zen Portal Login

Scenario: Successful Login

Given User opens Zen Portal
When User enters valid username and password
And Click Login button
Then Login should be successful


Scenario: Unsuccessful Login

Given User opens Zen Portal
When User enters invalid username and password
And Click Login button
Then Login should fail


Scenario: Validate Username Field

Given User opens Zen Portal
Then Username textbox should exist


Scenario: Validate Password Field

Given User opens Zen Portal
Then Password textbox should exist


Scenario: Validate Submit Button

Given User opens Zen Portal
Then Submit button should exist