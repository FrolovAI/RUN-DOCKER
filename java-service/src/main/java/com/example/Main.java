package com.example;

import static spark.Spark.*;
import java.sql.*;
import java.util.ArrayList;

public class Main {
public static void main(String[] args) {
port(8081);

get("/java", (req, res) -> "Java сервис работает!");

get("/java/users", (req, res) -> {
try {
Connection conn = DriverManager.getConnection(
"jdbc:mysql://db:3306/testdb",
"root",
"password"
);
Statement st = conn.createStatement();
ResultSet rs = st.executeQuery("SELECT name FROM users");

ArrayList<String> resList = new ArrayList<>();

while (rs.next()) {
resList.add(rs.getString("name"));
}

conn.close();
return resList.toString();
} catch (Exception e) {
return "Ошибка: " + e.getMessage();
}
});
}
}
