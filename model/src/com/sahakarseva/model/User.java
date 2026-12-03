package com.sahakarseva.model;

/** Abstract superclass of every person on the platform (see Fig 3.1). */
public abstract class User {
    protected final String userId;
    protected String name;
    protected String phone;
    protected String language;

    protected User(String userId, String name, String phone, String language) {
        this.userId = userId; this.name = name; this.phone = phone; this.language = language;
    }

    public boolean login(String otp) { return otp != null && otp.length() == 6; }
    public void updateProfile(String name, String language) { this.name = name; this.language = language; }
    /** Each kind of user sees a different home screen. */
    public abstract String getDashboard();
    public String getName() { return name; }
}
