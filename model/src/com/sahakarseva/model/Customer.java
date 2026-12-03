package com.sahakarseva.model;

import java.util.ArrayList;
import java.util.List;

public class Customer extends User {
    private final List<String> addresses = new ArrayList<>();
    private final boolean isInstitution;
    private final List<Booking> bookings = new ArrayList<>();   // places 0..*

    public Customer(String id, String name, String phone, String lang, boolean isInstitution) {
        super(id, name, phone, lang); this.isInstitution = isInstitution;
    }
    public void addAddress(String a) { addresses.add(a); }

    public Booking requestService(ServiceType type, String slot, boolean emergency) {
        Booking b = new Booking("SS-" + (24100 + bookings.size()), this, type, slot, addresses.get(0), emergency);
        bookings.add(b);
        return b;
    }
    public Review rateWorker(Booking b, int stars, String comment) { return b.addReview(new Review(stars, comment)); }
    @Override public String getDashboard() { return "Customer home: services, active bookings"; }
}
