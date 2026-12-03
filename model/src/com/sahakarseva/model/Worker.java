package com.sahakarseva.model;

import java.util.ArrayList;
import java.util.List;

public class Worker extends User {
    private VerificationStatus status = VerificationStatus.PENDING;
    private boolean available = true;
    private double lat, lon;
    private final List<Skill> skills = new ArrayList<>();          // composition 1..*
    private final WelfareAccount welfare = new WelfareAccount();   // composition 1
    private final List<Review> reviews = new ArrayList<>();

    public Worker(String id, String name, String phone, String lang, double lat, double lon) {
        super(id, name, phone, lang); this.lat = lat; this.lon = lon;
    }
    public void addSkill(Skill s) { skills.add(s); }
    void setStatus(VerificationStatus s) { status = s; }
    public boolean isVerified() { return status == VerificationStatus.VERIFIED; }
    public boolean isAvailable() { return available; }
    public boolean canDo(ServiceType t) { return skills.stream().anyMatch(s -> s.certifies(t) && s.isValid()); }
    public double distanceKm(double la, double lo) { return Math.hypot(la - lat, lo - lon) * 111; }

    public void acceptJob(Booking b) {
        if (!isVerified()) throw new IllegalStateException("only VERIFIED workers can accept jobs");
        available = false; b.assign(this);
    }
    public boolean startJob(Booking b, String otp) { return b.verifyOtp(otp); }
    public Invoice completeJob(Booking b, double material) { available = true; return b.complete(material); }

    /** derived attribute /averageRating */
    public double getAverageRating() { return reviews.stream().mapToInt(Review::getStars).average().orElse(0); }
    void addReview(Review r) { reviews.add(r); }
    public WelfareAccount getWelfare() { return welfare; }
    @Override public String getDashboard() { return "Worker home: job offers, wages, welfare"; }
}
