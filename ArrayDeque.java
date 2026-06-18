import java.util.*;

public class ArrayDequeExample {
    public static void main(String... args) {

        ArrayDeque<String> ad = new ArrayDeque<>();

        System.out.println("Is ad empty: " + ad.isEmpty());

        ad.add("red");
        ad.add("green");
        ad.add("yellow");
        ad.add("pink");
        ad.add("blue");

        List<String> temp = new ArrayList<>(ad);
        temp.remove(0);

        ad.clear();
        ad.addAll(temp);

        Scanner s = new Scanner(System.in);
        for (int i = 0; i < 5; i++) {
            ad.offer(s.nextLine());
        }

        List<String> li = new ArrayList<>();
        li.addAll(ad);

        if (li.size() > 4) {
            li.remove(4);
        }

        ad.clear();
        ad.addAll(li);

        for (String str : ad) {
            System.out.print(str + " ");
        }

        System.out.println();

        Collections.sort(li);

        ad.clear();
        ad.addAll(li);

        Iterator<String> is = ad.iterator();
        while (is.hasNext()) {
            System.out.print(is.next() + " ");
        }

        System.out.println();

        System.out.println("TopMost : " + ad.peek());

        ad.clear();
        System.out.println("Is Empty check : " + ad.isEmpty());
    }
}