package com.sahakarseva.model;

public class Payment {
    private final String txnId; private final PaymentMode mode; private final double amount;
    public Payment(String txnId, PaymentMode mode, double amount) { this.txnId = txnId; this.mode = mode; this.amount = amount; }
    public boolean pay() { return amount > 0; }      // gateway call in the real system
    public boolean refund() { return true; }
}
