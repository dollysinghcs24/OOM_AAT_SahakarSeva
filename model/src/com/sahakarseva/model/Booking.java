package com.sahakarseva.model;

import java.util.Random;

/** Central class; its operations are the events of the state diagram (Fig 4.1). */
public class Booking {
    private final String bookingId, slot, address;
    private final boolean isEmergency;
    private final Customer customer;
    private final ServiceType type;
    private BookingStatus status = BookingStatus.REQUESTED;
    private Worker worker;            // 0..1
    private Invoice invoice;          // composition 0..1
    private Review review;            // 0..1
    private final String otp = String.format("%04d", new Random().nextInt(10000));

    Booking(String id, Customer c, ServiceType t, String slot, String address, boolean emergency) {
        bookingId = id; customer = c; type = t; this.slot = slot; this.address = address; isEmergency = emergency;
    }
    void assign(Worker w) {
        require(BookingStatus.REQUESTED); worker = w; status = BookingStatus.ASSIGNED;
        NotificationHub.get().publish(new BookingEvent("BookingAssigned", this));
    }
    public boolean verifyOtp(String code) {
        require(BookingStatus.ASSIGNED);
        if (!otp.equals(code)) return false;
        status = BookingStatus.IN_SERVICE; return true;
    }
    Invoice complete(double material) {
        require(BookingStatus.IN_SERVICE);
        double labour = type.estimateFare(2) + (isEmergency ? 150 : 0);
        invoice = new Invoice(labour, material); status = BookingStatus.AWAITING_PAYMENT;
        return invoice;
    }
    public void settle(Payment p) {
        require(BookingStatus.AWAITING_PAYMENT);
        if (p.pay()) { worker.getWelfare().credit(invoice.getWelfareShare()); close(); }
    }
    public double cancel(boolean lessThanOneHourToSlot) {
        status = BookingStatus.CANCELLED; return lessThanOneHourToSlot ? 50 : 0;
    }
    void close() { status = BookingStatus.CLOSED; NotificationHub.get().publish(new BookingEvent("BookingClosed", this)); }
    Review addReview(Review r) { review = r; worker.addReview(r); return r; }

    private void require(BookingStatus s) {
        if (status != s) throw new IllegalStateException(bookingId + " is " + status + ", expected " + s);
    }
    public String getOtp() { return otp; }
    public String getId() { return bookingId; }
    public BookingStatus getStatus() { return status; }
    public ServiceType getType() { return type; }
    public Invoice getInvoice() { return invoice; }
}
