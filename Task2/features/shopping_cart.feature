Feature: Shopping Cart
  Scenario: Check Product Price Successfully
    Given User go to the given portal
    When User selects small size "S"
    And User selects the product which is lesser than 20 dollars
    And User adds 1 more quantity in the cart
    And User checkout the cart
    Then Check alert popout should match the cart amount
