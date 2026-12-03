package com.sahakarseva.model;

import java.time.LocalDate;

public class Skill {
    private final String certificateNo, issuedBy;
    private final LocalDate validTill;
    private final ServiceType certifies;
    public Skill(String no, String issuedBy, LocalDate validTill, ServiceType t) {
        certificateNo = no; this.issuedBy = issuedBy; this.validTill = validTill; certifies = t;
    }
    public boolean isValid() { return !validTill.isBefore(LocalDate.now()); }
    boolean certifies(ServiceType t) { return certifies.getCategory() == t.getCategory(); }
}
