package com.sahakarseva.model;

import java.util.ArrayList;
import java.util.List;

/** Aggregates its member workers (1 to 10..*). */
public class LabourCooperative {
    private final String societyId, registrationNo;
    private final List<String> servicePincodes = new ArrayList<>();
    private final List<Worker> members = new ArrayList<>();

    public LabourCooperative(String societyId, String registrationNo, List<String> pincodes) {
        this.societyId = societyId; this.registrationNo = registrationNo; servicePincodes.addAll(pincodes);
    }
    public void onboard(Worker w) { members.add(w); }
    public List<Worker> findWorkers(ServiceType t) {
        return members.stream().filter(w -> w.isVerified() && w.isAvailable() && w.canDo(t)).toList();
    }
    public List<String> getServicePincodes() { return servicePincodes; }
    public String getSocietyId() { return societyId; }
}
