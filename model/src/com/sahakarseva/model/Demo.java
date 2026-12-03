package com.sahakarseva.model;

import java.time.LocalDate;
import java.util.List;

/** Runs the sequence of Fig 5.2 on the model classes. */
public class Demo {
    public static void main(String[] args) {
        NotificationHub.get().subscribe(e -> System.out.println("  [push] " + e.type() + " for " + e.booking().getId()));

        ServiceType plumbing = new ServiceType(Category.PLUMBER, 240);
        LabourCooperative blc = new LabourCooperative("BLC", "KA/LCS/BNG/0412", List.of("560004", "560019"));
        CooperativeAdmin sec = new CooperativeAdmin("A-1", "K. Nagaraj", "9000000001", "kn", "Secretary");
        Worker manju = new Worker("W-1093", "Manjunath R.", "9000000002", "kn", 12.9420, 77.5730);
        manju.addSkill(new Skill("NSQF-L4-PLB-1093", "NSDC", LocalDate.of(2028, 3, 31), plumbing));
        blc.onboard(manju);
        sec.verifyWorker(manju);

        MatchingDispatcher dispatcher = new MatchingDispatcher();
        dispatcher.register(blc);

        Customer meera = new Customer("C-77", "Meera Rao", "9000000003", "en", false);
        meera.addAddress("14, 2nd Cross, Gandhi Bazaar, Basavanagudi");
        Booking b = meera.requestService(plumbing, "Today 4:00 pm", false);
        System.out.println(b.getId() + " " + b.getStatus());

        List<Worker> ranked = dispatcher.findWorkers(plumbing, "560004", 12.9416, 77.5750);
        System.out.println("ranked workers: " + ranked.stream().map(User::getName).toList());
        ranked.get(0).acceptJob(b);
        manju.startJob(b, b.getOtp());
        System.out.println(b.getId() + " " + b.getStatus());
        Invoice inv = manju.completeJob(b, 85);
        System.out.println("invoice total: Rs " + inv.getTotal());
        b.settle(new Payment("UPI-88213", PaymentMode.UPI, inv.getTotal()));
        meera.rateWorker(b, 5, "On time, clean work");
        System.out.println(b.getId() + " " + b.getStatus() + ", welfare balance Rs " + manju.getWelfare().getBalance()
                + ", rating " + manju.getAverageRating());
    }
}
