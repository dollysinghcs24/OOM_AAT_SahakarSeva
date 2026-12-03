package com.sahakarseva.model;

public class WelfareAccount {
    private double balance;
    private String insurancePolicyNo = "GPA-2026-BLC";
    public void credit(double amt) { balance += amt; }
    public double getBalance() { return balance; }
}
