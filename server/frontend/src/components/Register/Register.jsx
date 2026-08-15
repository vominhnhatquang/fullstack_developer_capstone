import React, { useState } from "react";
import "./Register.css";
import Header from "../Header/Header";

const Register = () => {
  const [userName, setUserName] = useState("");
  const [password, setPassword] = useState("");
  const [email, setEmail] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");

  const register = async (e) => {
    e.preventDefault();
    let register_url = window.location.origin + "/djangoapp/register";
    const res = await fetch(register_url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        userName: userName,
        password: password,
        firstName: firstName,
        lastName: lastName,
        email: email,
      }),
    });
    const json = await res.json();
    if (json.status) {
      sessionStorage.setItem("username", json.userName);
      sessionStorage.setItem("firstname", firstName);
      sessionStorage.setItem("lastname", lastName);
      window.location.href = window.location.origin + "/dealers";
    } else {
      alert("The user already exists.");
    }
  };

  return (
    <div>
      <Header />
      <div style={{ width: "50%", margin: "auto", marginTop: "5%" }}>
        <form onSubmit={register}>
          <div className="input_field">
            <label>Username</label>
            <input type="text" onChange={(e) => setUserName(e.target.value)} required />
          </div>
          <div className="input_field">
            <label>First Name</label>
            <input type="text" onChange={(e) => setFirstName(e.target.value)} required />
          </div>
          <div className="input_field">
            <label>Last Name</label>
            <input type="text" onChange={(e) => setLastName(e.target.value)} required />
          </div>
          <div className="input_field">
            <label>Email</label>
            <input type="email" onChange={(e) => setEmail(e.target.value)} required />
          </div>
          <div className="input_field">
            <label>Password</label>
            <input type="password" onChange={(e) => setPassword(e.target.value)} required />
          </div>
          <button className="register_button" type="submit">Register</button>
        </form>
      </div>
    </div>
  );
};

export default Register;
