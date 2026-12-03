package com.sahakarseva.model;

public class CooperativeAdmin extends User {
    private final String designation;
    public CooperativeAdmin(String id, String name, String phone, String lang, String designation) {
        super(id, name, phone, lang); this.designation = designation;
    }
    public void verifyWorker(Worker w) { w.setStatus(VerificationStatus.VERIFIED); }
    public void assignManually(Booking b, Worker w) { w.acceptJob(b); }
    public void resolveDispute(Booking b) { b.close(); }
    @Override public String getDashboard() { return "Cooperative console (" + designation + ")"; }
}
